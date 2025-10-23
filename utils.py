import requests

#BASE_URL = 'https://api-m.paypal.com'
BASE_URL = 'https://api-m.sandbox.paypal.com'

auth_url = f'{BASE_URL}/v1/oauth2/token'
create_draft_invoice_url = f'{BASE_URL}/v2/invoicing/invoices'
send_invoice_url = f'{BASE_URL}/v2/invoicing/invoices/DRAFT_INVOICE_ID/send'
create_payment_url = f'{BASE_URL}/v1/payments/payment'
create_payout_url = f'{BASE_URL}/v1/payments/payouts'


def validate_integer(str):
    try:
        return int(str.strip())
    except Exception:
        return None


def validate_float(str):
    try:
        return float(str.strip())
    except Exception:
        return None


def get_access_token(client_id, client_secret):
    auth = (client_id, client_secret)
    auth_data = {'grant_type': 'client_credentials'}
    response = requests.post(auth_url, auth=auth, data=auth_data)

    if response.status_code == 200:
        return response.json()['access_token']

    raise Exception("Error obtaining access toekn: " + response.text)