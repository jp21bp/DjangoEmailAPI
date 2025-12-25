### Gmail API Libraries
import os
from google.oauth2.credentials import Credentials  
    # Used to work with Gmail API once credentials are formed
from google.auth.transport.requests import Request
    # Used to request a new API once old one expires
from google_auth_oauthlib.flow import InstalledAppFlow
    # Gathers credentials from local file
from googleapiclient.discovery import build
    # Buils the GMail API client
from googleapiclient.errors import HttpError
    # USed to display errors
from email.message import EmailMessage
import base64
from typing import Literal
from datetime import datetime, timedelta

#### GMail API setup
### Scope of gmail api
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose",
    "https://www.googleapis.com/auth/calendar.events.owned",
]



### Gathering credentials
def gather_credentials():
    creds = None
    TOKEN_PATH = os.path.join(
        os.getcwd(), "./Env/token.json"
    )
    CREDS_PATH = os.path.join(
        os.getcwd(), "./Env/credentials.json"
    )
    # print(os.getcwd())
    # if os.path.exists(TOKEN_PATH): print('ONE')
    # if os.path.exists(CREDS_PATH): print('TWO')
    # if os.path.exists('randomt.txt'): print('THREE')
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDS_PATH, SCOPES
            )
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())
    return creds

















#### Getting emails
def getEmails(numEmails: int = 10) -> dict:
    creds = gather_credentials()
    to_return = {}
    try:
        service = build('gmail', 'v1', credentials=creds)
        results = (
            service.users().messages()
            .list(maxResults = numEmails, userId="me", labelIds=["INBOX"])
                #Note: technically "INBOX" shows "ALL MAIL" mail
            .execute()
        )

        messages = results.get("messages", [])
        if not messages:
            print("No messages found.")
            return to_return
    
    except HttpError as error:
        print(f"Error: {error}")

    for msg in messages:
        txt = (
            service.users().messages()
            .get(userId="me", id=msg["id"]).execute()
        )
        try:
            payload = txt['payload']
            headers = payload['headers']
            body = payload['body']
            parts = payload['parts']
        except: continue
        for data in headers:
            if data['name'] == 'Subject':
                to_return["subject"] = data['value']
            if data['name'] == "From":
                to_return["author"] = data['value']
            if data['name'] == 'To':
                to_return["to"] = data['value']
        encoded_body = parts[0]['body']['data']
        encoded_body = encoded_body.replace("-","+").replace("_","/")
            #Necessary to decode the email properly
        decoded_data = base64.b64decode(encoded_body)
        decoded_data = decoded_data.decode('utf-8')
        to_return['email_thread'] = decoded_data
        # break
    
    print(to_return)
    return to_return



















##### Sending emails
def write_email(
    to: Literal['jparra2357@gmail.com', 'peujah65@gmail.com'],
    subject: str,
    content: str,
) -> str:
    """Write and send an email"""
    creds = gather_credentials()
    try:
        service = build("gmail", "v1", credentials=creds)
        message = EmailMessage()

        message.set_content(content)

        message["To"] = to
        message["From"] = "jparra2357@gmail.com"
        message["Subject"] = subject

        # encoded message
        encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()

        create_message = {"raw": encoded_message}
        send_message = (
            service.users()
            .messages()
            .send(userId="me", body=create_message)
            .execute()
        )
        print(f'Message Id: {send_message["id"]}')
    except HttpError as error:
        print(f"An error occurred: {error}")
    return f"Email sent to {to} with subject '{subject}'"





















#### Checking day's avaialbility
def check_day_availability(
    start: datetime, 
    end: datetime,  
    event_duration: int = 30,
) -> str:
    creds = gather_credentials()
    day = start.strftime("%b %d")
    try:
        service = build("calendar", "v3", credentials=creds)
        events_result = (
            service.events()
            .list(
                calendarId="primary",
                timeMin=start.isoformat(),
                timeMax=end.isoformat(),
                # maxResults=10,
                singleEvents=True,
                orderBy="startTime",
            )
            .execute()
        )
        events = events_result.get("items", [])
    
    except HttpError as error:
        print(f"Error occured: {error}")

    if not events:
        print(f"Available on {day} from 700 to 1700\n")
        return f"Available on {day} from 700 to 1700\n"
    
    duration_delta = timedelta(minutes  = event_duration)
    entry_time = 700
    exit_time = 1700
    add_entry, add_exit = True, True 
    available_times = {
        "start":[],
        "end": [],
    }

    for i, event in enumerate(events):
        ### Getting the start and end times of the planned event
        planned_event_start = event["start"].get("dateTime", event["start"].get("date"))
        planned_event_end = event["end"].get("dateTime", event["end"].get("date"))
        
        
        ### Transforming times into datetime iso format
        start_datetime = datetime.fromisoformat(planned_event_start)
        end_datetime = datetime.fromisoformat(planned_event_end)

        ### Adding the event duration to the already planned events
            # This yields the latest available to start the new event
            # Note: latest avaialbility for new event 
                    # = start time of planned event - new event's duration
        latest_availability = start_datetime - duration_delta
        latest_availability = int(
            f"{latest_availability.hour}{latest_availability.minute:0>2d}"
        )
        
        ### Calculating the earliest availability to start new event
            # NOte: earliest availability = end of the planned event
        earliest_avaialability = int(
            f"{end_datetime.hour}{end_datetime.minute:0>2d}"
        )
        
        ### Edge cases
        if latest_availability < entry_time and earliest_avaialability > exit_time:
            # This would be an event that takes up the whole day
            # Ex: 600 - 1800
            break
        elif latest_availability > exit_time or earliest_avaialability < entry_time:
            # IF the end of a meeting happens BEFORE 7AM, then 
                    # it wouldn't matter registering the start of 
                    # that meeting, since it would ALSO be before
                    # 7 AM
                # The same can be said if beginning of event is 
                        # AFTER 1700, end of day
            # Ex: meeting 5am - 630am
                # End @ 630 am => continue to next event
            # Ex: 1800 - 1900
                # Start @ 1800 > 1700 = > continue to next eventx
            continue
        elif latest_availability < entry_time and earliest_avaialability > entry_time:
            # This is the case for when the event starts before entry time
                    # but it ends after the entry time
            # EX: 600 - 800
            # In this case, we won't add 700 to available start times
                # Since the earliest start time starts at 800
            add_entry = False
            available_times["start"].append(earliest_avaialability)
        elif latest_availability < exit_time and earliest_avaialability > exit_time:
            # This is when an event starts before exit time but ends afterwards
            # EX: 1600 - 1800
            # In this case we won't add 1700 to available end times
                # Since the latest time for availbility if 1600 - meeting_duration
            add_exit = False
            available_times["end"].append(latest_availability)
        else:
            available_times["start"].append(earliest_avaialability)
            available_times["end"].append(latest_availability)

    
    ### Adding the beggining of the day and end of the day
    if add_entry: available_times['start'].insert(0, entry_time)
    if add_exit: available_times['end'].append(exit_time)
        
    ### Base check
    # for i, event in enumerate(events):
    #     start = event["start"].get("dateTime", event["start"].get("date"))
    #     end = event["end"].get("dateTime", event["end"].get("date"))
    #     print(f"Event {i} start: {start}")
    #     print(f"Event {i} end: {end}")



    result = f"Available times on {day} are:\n"
    event_duration_percentage = (event_duration / 60) * 100
    for start, end in zip(available_times['start'], available_times['end']):
        if start + event_duration_percentage > exit_time : break
        if start >= end: continue
        result += f"{start} to {end}\n"

    print(f"Iterated: {result}")
    return result





















#### Checking general availability across many days
def check_availability(
    start: str, # Will be in iso format
    end: str,   # Will be in iso format
    event_duration: int = None,
) -> str:
    """Check avaialable timings by referencing a Google calendar"""
    start = datetime.fromisoformat(start)
    end = datetime.fromisoformat(end)
    day_diff = end - start
    day_diff = day_diff.days
    day_delta = timedelta(days = 1)
    tmp_start = start
    tmp_end = start + day_delta
    result = ""
    for i in range(day_diff):
        result += check_day_availability(tmp_start, tmp_end, event_duration)
        result += '\n'
        tmp_start = tmp_end
        tmp_end = tmp_end + day_delta
    print(f"FINAL: {result}")
    return result













def schedule_event(
    # attendees: dict[str, str], 
    subject: str, 
    preferred_day: str,
    time_start: str,
    duration: str
) -> str:
    """Schdule a meeting on google calendar"""
    creds = gather_credentials()
    try: 
        service = build("calendar", "v3", credentials=creds)

        ### Preprocessing
        start = preferred_day + "T" + time_start + "-05:00"
        start_dt = datetime.fromisoformat(start)
        end_dt = start_dt + timedelta(minutes=duration)
        end = end_dt.isoformat()


        ### Create the events
        event = {
            'summary': subject,
            # 'location': '800 Howard St., San Francisco, CA 94103',
            # 'description': 'A chance to hear more about Google\'s developer products.',
            'start': {
                'dateTime': start,
                'timeZone': 'America/New_York',
            },
            'end': {
                'dateTime': end,
                'timeZone': 'America/New_York',
            },
            # 'recurrence': [
            #     'RRULE:FREQ=DAILY;COUNT=2'
            # ],
            'attendees': [{'email': 'jparra2357@gmail.com'},],
            # 'reminders': {
            #     'useDefault': False,
            #     'overrides': [
            #         {'method': 'email', 'minutes': 24 * 60},
            #         {'method': 'popup', 'minutes': 10},
            #     ],
            # },
        }

        event = service.events().insert(calendarId='primary', body=event).execute()
        print(f"Event created: {event.get('htmlLink')}")
    except HttpError as error:
        print(f"An error occured: {error}")
    return f"Meeting '{subject}' scheduled for {preferred_day}"




