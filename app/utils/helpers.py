# from datetime import datetime, timezone

# def convert_iso_datetime(iso_str):
#     # Parse ISO format as UTC
#     dt_utc = datetime.strptime(iso_str, "%Y-%m-%dT%H:%M:%S.%fZ").replace(tzinfo=timezone.utc)
    
#     # Convert to local time
#     local_tz = datetime.now().astimezone().tzinfo
#     return dt_utc.astimezone(local_tz)