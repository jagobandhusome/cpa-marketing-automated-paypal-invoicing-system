import time
import json
import requests
import pandas as pd
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
from urllib.request import urlopen
import tkinter.messagebox as messagebox
from tkcalendar import Calendar, DateEntry
from utils import (
    create_draft_invoice_url, send_invoice_url, get_access_token, validate_float, validate_integer
)
#Client ID = Ab-
#Secret Key = 
#Sandbox client id: 
#Sandbox secret key: 
#country code: 1
#Remaining phone number: 123456
#abc@gmail.com
#iPhone 12 max pro screen protector
#Product description: Please pay the due bill of iphone 12 max pro screen protector as soon as possible what you have purchased. 
#Ignore if you receive this email as a wrong email or call us
#Thanks for buying product fro us


class Invoicing(tk.Tk):
    
    def __init__(self):
        super().__init__()
        # Add this to only generate the UUID once
        self.title('Paypal Invoice Sending System. Developed by JB. Whatsapp +8801911852314')
        self.iconbitmap('paypal.ico')
        #self.tk.call('wm', 'iconphoto', self._w, tk.PhotoImage(file='paypal.png'))


        window_width = 760
        window_height = 560
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2)
        self.geometry(f"{window_width}x{window_height}+{x}+{y}")
        self.config(padx=10, pady=10)

        self.access_token = None
        self.excel_file_path = ''
        self.config(bg='lightblue')
        self._create_widgets()
        self._generate_uuid_once()


    def _generate_uuid_once(self):
        """Generates a UUID once, saves it to a file, and displays it in a message box with a copy option."""
        uuid_file = 'uuid.txt'

        # Check if the UUID file already exists
        if not os.path.exists(uuid_file):
            # Generate a new UUID
            new_uuid = os.popen("wmic csproduct get UUID").read().split()[1]
            # Save the UUID to a file
            with open(uuid_file, 'w') as f:
                f.write(new_uuid)
            try:
                #pcuuid = os.popen("wmic csproduct get UUID").read().split()[1];
                data = requests.post("https://your_domain.com/api_response.php",data={"api_key":"ccccccccc", "uuid":new_uuid,"status":"Active"})
                data = data.json()
                #print(data)
                
                if data.get("status") == 'Active':
                    exp_date = data.get('expire_date')
                    res = urlopen('http://just-the-time.appspot.com/')
                    full_date_today = res.read().strip()
                    unicode_date_today = full_date_today.decode('utf-8')
                    date_today = str(pd.to_datetime(unicode_date_today).date())            

                    try:
                        if exp_date < date_today :
                            #print("expired")
                            self._show_uuid_messagebox('Your License Has Been Expired!')
                        else:
                            self.update_button_state_enable()
                            self._show_uuid_messagebox('You Have Active License. Enjoy it!')
                    except Exception as err:
                        #print("error")
                        self._show_uuid_messagebox('License Checking in Exception!')
                else:
                    #print("error")
                    self._show_uuid_messagebox('Your PC may not Registered or License is Inactive!. \n Here is Your UUID \n'+new_uuid)
            except:
                os._exit(0)
    
            #self._show_uuid_messagebox(new_uuid)
            
        else:
            # Generate a new UUID
            new_uuid = os.popen("wmic csproduct get UUID").read().split()[1]
            # UUID file already exists, read the existing UUID
            with open(uuid_file, 'w') as f:
                f.write(new_uuid)
            try:
                data = requests.post("https://your_domain.com/api_response.php",data={"api_key":"rrrrrrr", "uuid":new_uuid,"status":"Active"})
                data = data.json()
                #print(data)
                
                if data.get("status") == 'Active':
                    exp_date = data.get('expire_date')
                    res = urlopen('http://just-the-time.appspot.com/')
                    full_date_today = res.read().strip()
                    unicode_date_today = full_date_today.decode('utf-8')
                    date_today = str(pd.to_datetime(unicode_date_today).date())            

                    try:
                        if exp_date < date_today :
                            #print("expired")
                            self._show_uuid_messagebox('Your License Has Been Expired!')
                        else:
                            self.update_button_state_enable()
                            self._show_uuid_messagebox('You Have Active License. Enjoy it!')
                            
                    except Exception as err:
                        #print("error")
                        self._show_uuid_messagebox('License Checking in Exception!')
                else:
                    #print("error")
                    self._show_uuid_messagebox('Your PC may not Registered or License is Inactive!. \n Here is Your UUID \n'+new_uuid)
            except:
                os._exit(0)
    

    def update_button_state_enable(self):
        self.execute_button.config(state=tk.NORMAL)

    def update_button_state_disable(self):
       self.execute_button.config(state=tk.DISABLED)

    def _show_uuid_messagebox(self, uuid_value):
        """Displays a message box with the UUID, custom styling, and a copy option."""
        # Create a simple pop-up window to show the UUID and allow copying
        def copy_to_clipboard():
            self.clipboard_clear()  # Clear the clipboard first
            self.clipboard_append(uuid_value)  # Append the UUID to the clipboard
            self.update()  # Update the clipboard
            self._show_copied_popup()

        # Create the popup window
        popup = tk.Toplevel(self)

        # Customizing the popup window (light blue background, deep green text)
        popup.configure(bg='#ADD8E6')  # Light blue background

        # Custom title bar (Deep blue background and hiding default title bar)
        popup.overrideredirect(True)  # Hide the default title bar

        # Create a custom title bar
        title_bar = tk.Frame(popup, bg='#00008B', relief='raised', bd=2)  # Deep blue title bar
        title_bar.pack(fill=tk.X)

        title_label = tk.Label(title_bar, text="License Status", bg='#00008B', fg='white')  # White text on blue title bar
        title_label.pack(side=tk.LEFT, padx=10)

        # Create a close button for the custom title bar
        def close_popup():
            popup.destroy()

        close_button = tk.Button(title_bar, text="X", command=close_popup, bg='#00008B', fg='white', relief='flat')
        close_button.pack(side=tk.RIGHT, padx=10)

        # Allow title bar dragging functionality
        def start_drag(event):
            popup.x = event.x
            popup.y = event.y

        def on_drag(event):
            x = event.x_root - popup.x
            y = event.y_root - popup.y
            popup.geometry(f"+{x}+{y}")

        title_bar.bind("<Button-1>", start_drag)
        title_bar.bind("<B1-Motion>", on_drag)

        # Label with the UUID (deep green text color)
        label = tk.Label(popup, text=f"{uuid_value}", bg='#ADD8E6', fg='#006400', font=("Arial", 12, "bold"))  # Deep green text
        label.pack(pady=20)

        # Add a copy button
        copy_button = tk.Button(popup, text="Copy to Clipboard", command=copy_to_clipboard, bg='#006400', fg='white')  # Deep green button
        copy_button.pack(pady=10)

        # Add a close button
        close_button = tk.Button(popup, text="Close", command=popup.destroy, bg='#006400', fg='white')  # Deep green button
        close_button.pack(pady=10)

        # Center the popup window on the screen
        window_width = 400
        window_height = 250
        screen_width = popup.winfo_screenwidth()
        screen_height = popup.winfo_screenheight()
        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2)
        popup.geometry(f"{window_width}x{window_height}+{x}+{y}")

    def _show_copied_popup(self):
        """Displays a custom pop-up window to notify that the UUID has been copied."""
        copied_popup = tk.Toplevel(self)
        copied_popup.configure(bg='#ADD8E6')  # Light blue background
        copied_popup.overrideredirect(True)  # Hide the default title bar

        # Custom title bar (Deep blue background)
        title_bar = tk.Frame(copied_popup, bg='#00008B', relief='raised', bd=2)  # Deep blue title bar
        title_bar.pack(fill=tk.X)

        title_label = tk.Label(title_bar, text="Copied", bg='#00008B', fg='white')  # White text on blue title bar
        title_label.pack(side=tk.LEFT, padx=10)

        # Create a close button for the custom title bar
        def close_copied_popup():
            copied_popup.destroy()

        close_button = tk.Button(title_bar, text="X", command=close_copied_popup, bg='#00008B', fg='white', relief='flat')
        close_button.pack(side=tk.RIGHT, padx=10)

        # Allow title bar dragging functionality
        def start_drag(event):
            copied_popup.x = event.x
            copied_popup.y = event.y

        def on_drag(event):
            x = event.x_root - copied_popup.x
            y = event.y_root - copied_popup.y
            copied_popup.geometry(f"+{x}+{y}")

        title_bar.bind("<Button-1>", start_drag)
        title_bar.bind("<B1-Motion>", on_drag)

        # Label with the copied message (deep green text)
        label = tk.Label(copied_popup, text="UUID copied to clipboard successfully!", bg='#ADD8E6', fg='#006400', font=("Arial", 12, "bold"))
        label.pack(pady=20)

        # Close button to close the popup
        close_button = tk.Button(copied_popup, text="Close", command=copied_popup.destroy, bg='#006400', fg='white')  # Deep green button
        close_button.pack(pady=10)

        # Center the popup window on the screen
        window_width = 320
        window_height = 150
        screen_width = copied_popup.winfo_screenwidth()
        screen_height = copied_popup.winfo_screenheight()
        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2)
        copied_popup.geometry(f"{window_width}x{window_height}+{x}+{y}")


    def _create_widgets(self):
        row = 0
        label_bg_color = 'lightblue'  # To ensure uniform background for labels
        entry_bg_color = 'white'      # To have a contrasting color for text entries
        label_bg_color = '#E0F7FA'  # Light blue background
        label_text_color = '#00796B'  # Dark teal for labels
        entry_bg_color = 'white'  # White entry background
        button_bg_color = '#00796B'  # Dark teal buttons
        button_text_color = 'white'  # White text on buttons

        # Client ID
        id_label = tk.Label(self, text="Paypal API Client ID: ", bg=label_bg_color)
        id_label.grid(row=row, column=0, pady=5, sticky='e')

        self.client_id = tk.StringVar()
        client_id_entry = tk.Entry(self, textvariable=self.client_id, width=90)
        client_id_entry.grid(row=row, column=1, pady=5)
        row += 1

        # Client Secret
        secret_label = tk.Label(self, text="Paypal API Client Secret: ", bg=label_bg_color)
        secret_label.grid(row=row, column=0, pady=5, sticky='e')

        self.client_secret = tk.StringVar()
        client_secret_entry = tk.Entry(self, textvariable=self.client_secret, width=90)
        client_secret_entry.grid(row=row, column=1, pady=5)
        row += 1

        # Country Code
        code_label = tk.Label(self, text="Phone's Country Code: ", bg=label_bg_color)
        code_label.grid(row=row, column=0, pady=5, sticky='e')

        self.code = tk.StringVar()
        code_entry = tk.Entry(self, textvariable=self.code, width=90)
        code_entry.grid(row=row, column=1, pady=5)
        row += 1

        # Phone No
        phone_label = tk.Label(self, text="Remaining Phone No: ", bg=label_bg_color)
        phone_label.grid(row=row, column=0, pady=5, sticky='e')

        self.phone = tk.StringVar()
        phone_entry = tk.Entry(self, textvariable=self.phone, width=90)
        phone_entry.grid(row=row, column=1, pady=5)
        row += 1

        # Primary Recipient
        pr_label = tk.Label(self, text="Primary Invoice Recipient Email: ", bg=label_bg_color)
        pr_label.grid(row=row, column=0, pady=5, sticky='e')

        self.pr = tk.StringVar()
        pr_entry = tk.Entry(self, textvariable=self.pr, width=90)
        pr_entry.grid(row=row, column=1, pady=5)
        row += 1

        # Currency
        currency_label = tk.Label(self, text="Invoice Currency: ", bg=label_bg_color)
        currency_label.grid(row=row, column=0, pady=5, sticky='e')

        currencies = ['AUD', 'GBP', 'SGD', 'USD']
        self.currency = tk.StringVar()
        self.currency.set(currencies[3])
        currency_dropdown = tk.OptionMenu(self, self.currency, *currencies)
        currency_dropdown.grid(row=row, column=1, pady=5)
        row += 1

        # Email per round
        email_label = tk.Label(self, text="Emails Per Round: ", bg=label_bg_color)
        email_label.grid(row=row, column=0, pady=5, sticky='e')

        self.email_per_round = tk.StringVar()
        email_entry = tk.Entry(self, textvariable=self.email_per_round)
        email_entry.grid(row=row, column=1, pady=5, sticky='w')
        row += 1

        # Sleep per round
        seconds_label = tk.Label(self, text="Sleep/Round (Seconds): ", bg=label_bg_color)
        seconds_label.grid(row=row, column=0, pady=5, sticky='e')

        self.sleep_seconds = tk.StringVar()
        seconds_entry = tk.Entry(self, textvariable=self.sleep_seconds)
        seconds_entry.grid(row=row, column=1, pady=5, sticky='w')
        row += 1

        # Choose File
        def _choose_file():
            self.excel_file_path = filedialog.askopenfilename(filetypes=[("Excel File", "*.xlsx")])
            if self.excel_file_path:
                file_path_label.config(text=self.excel_file_path, bg=label_bg_color)

        choose_file_label = tk.Label(self, text="Invoice Recepient Client List in Excel File: ", bg=label_bg_color)
        choose_file_label.grid(row=row, column=0, pady=5, sticky='e')
        choose_file_button = tk.Button(self, text="Choose Invoice Recipient Excel File", command=_choose_file, bg=button_bg_color, fg=button_text_color)
        choose_file_button.grid(row=row, column=1, sticky='w', pady=5)
        row += 1
        file_path_label = tk.Label(self, text="No File Selected", bg=label_bg_color)
        file_path_label.grid(row=row, column=1, sticky='w', pady=5)
        row += 1

        # Amount
        amount_label = tk.Label(self, text="Billing Amount on Invoice: ", bg=label_bg_color)
        amount_label.grid(row=row, column=0, pady=5, sticky='e')

        self.amount = tk.StringVar()
        amount_entry = tk.Entry(self, textvariable=self.amount)
        amount_entry.grid(row=row, column=1, pady=5, sticky='w')
        row += 1

        # Item Name
        item_name_label = tk.Label(self, text="Item Name on the Invoice: ", bg=label_bg_color)
        item_name_label.grid(row=row, column=0, pady=5, sticky='e')

        self.item_name = tk.StringVar()
        item_name_entry = tk.Entry(self, textvariable=self.item_name, width=90)
        item_name_entry.grid(row=row, column=1, pady=5, sticky='w')
        row += 1

        # Description
        desc_label = tk.Label(self, text="Description of Product/Invoice: ", bg=label_bg_color)
        desc_label.grid(row=row, column=0, pady=5, sticky='e')

        self.desc = tk.StringVar()
        desc_entry = tk.Entry(self, textvariable=self.desc, width=90)
        desc_entry.grid(row=row, column=1, pady=5, sticky='w')
        row += 1

        # Note
        note_label = tk.Label(self, text="Note to Seller: ", bg=label_bg_color)
        note_label.grid(row=row, column=0, pady=5, sticky='e')

        self.note = tk.StringVar()
        note_entry = tk.Entry(self, textvariable=self.note, width=90)
        note_entry.grid(row=row, column=1, pady=5, sticky='w')
        row += 1

        # T&C
        tc_label = tk.Label(self, text="Terms and Conditions: ", bg=label_bg_color)
        tc_label.grid(row=row, column=0, pady=5, sticky='e')

        self.tc = tk.StringVar()
        tc_entry = tk.Entry(self, textvariable=self.tc, width=90)
        tc_entry.grid(row=row, column=1, pady=5, sticky='w')
        row += 1

        # Due Date
        due_date_label = tk.Label(self, text="Invoice Amount Paying Due Date: ", bg=label_bg_color)
        due_date_label.grid(row=row, column=0, pady=5, sticky='e')

        self.due_date_entry = DateEntry(self, width=12, background='orange', foreground='white',
                                        borderwidth=3)
        self.due_date_entry.grid(row=row, column=1, pady=5, sticky='w')
        row += 1

        # Execute button
        #execute_button = tk.Button(self, text="Start Blasting", command=self._execute, fg='white', bg='#006400')
        #execute_button.grid(row=row, columnspan=2, pady=5, sticky='we')

        # Initialize the button with disabled state
        self.execute_button = tk.Button(self, text="Start Blasting", command=self._execute, fg='white', bg='#006400', state='disabled')
        self.execute_button.grid(row=row, columnspan=2, pady=5, sticky='we')

    def _execute(self):
        client_id = self.client_id.get().strip()
        client_secret = self.client_secret.get().strip()
        currency = self.currency.get().strip()
        code = self.code.get().strip()
        phone = self.phone.get().strip()
        email_per_round = self.email_per_round.get().strip()
        seconds = self.sleep_seconds.get().strip()
        amount = self.amount.get().strip()
        item_name = self.item_name.get().strip()
        description = self.desc.get().strip()

        check_empty = [
            client_id, client_secret, currency, code, phone, email_per_round, seconds, self.excel_file_path, amount, item_name, description
        ]
        if not all(check_empty):
            messagebox.showerror("Error", "Enter/select value for all fields")
            return

        emails_per_round = validate_integer(email_per_round)
        if emails_per_round == None:
            messagebox.showerror("Error", "Enter valid integer for email per round")
            return

        sleep_per_round = validate_float(seconds)
        if validate_float(amount) == None or sleep_per_round == None:
            messagebox.showerror("Error", "Amount or sleep time is incorrect")
            return

        try:
            self.access_token = get_access_token(client_id, client_secret)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to get access token: {str(e)}")
            return

        self._send_invoice(emails_per_round, sleep_per_round)

    def _send_invoice(self, emails_per_round, sleep_per_round):
        email_batches = []
        df = pd.read_excel(self.excel_file_path)
        batch = {}
        for index, row in df.iterrows():
            if index != 0 and index % emails_per_round == 0:
                email_batches.append(batch.copy())
                batch = {}
            batch[row['email']] = row['status']
            df.at[index, 'status'] = 'not sent'

        if batch:
            email_batches.append(batch.copy())

        send_data = {
            'notification': {
                'send_to_recipient': False
            }
        }
        for email_batch in email_batches:
            emails = list(email_batch.keys())
            #print('Sending invoice to batch: ', emails)
            draft_invoice_id = self._create_draft_invoice(emails)
            if draft_invoice_id:
                self._show_uuid_messagebox('Draft Invoice Created: ', draft_invoice_id)
                #print('Draft Invoice Created: ', draft_invoice_id)
                send_url = send_invoice_url.replace('DRAFT_INVOICE_ID', draft_invoice_id)
                headers = {
                    'Content-Type': 'application/json',
                    'Authorization': f'Bearer {self.access_token}',
                    'Prefer': 'return=representation'
                }
                response = requests.post(url=send_url, headers=headers, data=json.dumps(send_data))
                if response.status_code >= 500:
                    #print('Error from paypal server: ' + response.text)
                    self._show_uuid_messagebox('Error from paypal server: ' + response.text)
                elif response.status_code >= 400:
                    self._show_uuid_messagebox('Error sending invoice to current batch: ' + response.text)
                    #print('Error sending invoice to current batch: ' + response.text)
                else:
                    #print('Invoice sent')
                    self._show_uuid_messagebox('Invoice sent')
                    for index, row in df.iterrows():
                        if email_batch.get(row['email']):
                            df.at[index, 'status'] = 'sent'

                df.to_excel(self.excel_file_path, index=False)

            time.sleep(sleep_per_round)

    def _create_draft_invoice(self, emails) -> str:
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.access_token}',
            'Prefer': 'return=representation'
        }
        payload = self._get_payload(emails)
        response = requests.post(url=create_draft_invoice_url, headers=headers, data=json.dumps(payload))
        if response.status_code == 201:
            return response.json()['id']
        else:
            #print('Error creating draft invoice: ' + response.text)
            self._show_uuid_messagebox('Error creating draft invoice: ' + response.text)
            return None

    def _get_payload(self, emails):
        return {
            'detail': {
                'currency_code': self.currency.get().strip(),
                'note': self.note.get().strip(),
                'terms_and_conditions': self.tc.get().strip(),
            },
            'invoicer': {
                'phones': [
                    {
                        'country_code': self.code.get().strip(),
                        'national_number': self.phone.get().strip(),
                        'phone_type': 'MOBILE'
                    }
                ]
            },
            'primary_recipients': [{'billing_info': {'email_address': email}} for email in emails],
            'additional_recipients': emails,
            'items': [
                {
                    'name': self.item_name.get().strip(),
                    'description': self.desc.get().strip(),
                    'quantity': '1',
                    'unit_amount': {
                        'currency_code': self.currency.get().strip(),
                        'value': self.amount.get().strip()
                    },
                    'unit_of_measure': 'AMOUNT'
                }
            ],
            'amount': {
                'breakdown': {
                    'item_total': {
                        'currency_code': self.currency.get().strip(),
                        'value': self.amount.get().strip()
                    }
                },
                'currency_code': self.currency.get().strip()
            }
        }

if __name__ == "__main__":
    app = Invoicing()
    app.mainloop()