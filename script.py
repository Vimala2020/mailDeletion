import os
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials

SCOPES = ['https://www.googleapis.com/auth/gmail.modify']

def authenticate():
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds or not creds.valid:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    return creds

def delete_category(service, category):
    query = f'category:{category}'
    results = service.users().messages().list(userId='me', q=query).execute()
    messages = results.get('messages', [])

    for msg in messages:
        service.users().messages().trash(userId='me', id=msg['id']).execute()

    print(f'Deleted {len(messages)} messages from {category}')

def main():
    creds = authenticate()
    service = build('gmail', 'v1', credentials=creds)

    delete_category(service, 'promotions')
    delete_category(service, 'social')
    delete_category(service, 'updates')

if __name__ == '__main__':
    main()