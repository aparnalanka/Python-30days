
print("Day04 Coding (Part a) ")
print('-'*50)
print("Log Counter\n")


log = """INFO: server started
WARN: disk space low
ERROR: login failed
INFO: user created
ERROR: payment timeout
info: cache cleared
  WARN: retry limit reached
  TRACE: erer
  wwerewr


DEBUG: token refreshed
"""

info_count = 0
warn_count = 0
error_count = 0
other_count = 0

log_lines=log.splitlines()
error_messages = []

for line in log_lines:
    line=line.lower().strip()
    if line == "":
        continue
    elif line.startswith("info:"):
        info_count+=1
    elif line.startswith("warn:"):
        warn_count+=1
    elif line.startswith("error:"):
        error_count+=1
        error_messages.append(line.split(":",1)[1].strip())
    else:
        other_count+=1

print(f"INFO {info_count}, ERROR {error_count}, WARN {warn_count}, Other {other_count}")

for message in error_messages:
    print(message)
    


    