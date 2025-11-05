from datetime import datetime, timezone, timedelta


utc_time = datetime(2024, 1, 15, 12, 0, 0, tzinfo=timezone.utc)


moscow_tz = timezone(timedelta(hours=3))


moscow_time = utc_time.astimezone(moscow_tz)

print(f"UTC время: {utc_time}")        # 2024-01-15 12:00:00+00:00
print(f"Московское время: {moscow_time}")  # 2024-01-15 15:00:00+03:00
