import re
import sys
from collections import defaultdict
from datetime import datetime

# --- 1. Hard-coded file path (from your script) ---
# Replace this with your actual log file path
LOG_FILE_PATH = "sample.log"

# --- 2. Hard-coded keywords (from your script) ---
EVENT_KEYWORDS = {
    "ERROR": "Error",
    "WARNING": "Warning",
    "LOGIN_FAILED": "Failed Login",
    "LOGIN_SUCCESS": "Successful Login",
    "ACCESS_DENIED": "Access Denied",
    "INFO": "Info" # Added this one as an example
}

# --- 3. Robust parsing (from my script) ---

# Regular expression to parse a log line.
LOG_REGEX = re.compile(r'\[(.*?)\] \[(.*?)\] (.*)')

def parse_log_line(line):
    """
    Parses a single log line into a structured dictionary.
    Returns None if the line doesn't match the expected format.
    """
    match = LOG_REGEX.match(line.strip())
    if not match:
        # Fallback for lines that don't match the regex
        return {
            'timestamp': None,
            'level': 'UNKNOWN',
            'message': line.strip(),
            'raw': line.strip()
        }

    timestamp_str, level, message = match.groups()
    
    try:
        timestamp = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
    except ValueError:
        timestamp = None # Fallback for unparseable timestamps

    return {
        'timestamp': timestamp,
        'level': level.upper(),
        'message': message,
        'raw': line.strip()
    }

def read_and_parse_logs(filepath):
    """
    Opens and parses an entire log file.
    (Combines my `parse_log_file` and your `read_logs`)
    """
    parsed_logs = []
    try:
        with open(filepath, 'r') as f:
            for line in f:
                parsed_log = parse_log_line(line)
                if parsed_log:
                    parsed_logs.append(parsed_log)
    except FileNotFoundError:
        print(f"Error: Log file not found at '{filepath}'", file=sys.stderr)
        return []
    except Exception as e:
        print(f"Error reading log file: {e}", file=sys.stderr)
        return []
        
    if not parsed_logs:
        print(f"Warning: No valid log lines found in '{filepath}'.", file=sys.stderr)
        
    return parsed_logs

# --- 4. Analysis and Console Output (like your script) ---
def analyze_logs(logs, keywords_dict):
    """
    Analyzes parsed logs and correlates events based on the keyword dictionary.
    """
    # Use defaultdict(list) just like your script
    event_summary = defaultdict(list)
    
    for log in logs:
        # We check the raw line, just as your script did
        line_upper = log['raw'].upper()
        
        for key, description in keywords_dict.items():
            # Check if the KEY (e.g., "ERROR") is in the uppercase line
            if key in line_upper:
                # Store the raw line under the DESCRIPTION (e.g., "Error")
                event_summary[description].append(log['raw'])
                # Break to avoid double-counting (e.g., if "ERROR" and "ACCESS_DENIED" are in one line)
                break 
    
    return event_summary

# --- Main execution block (like your script) ---
if __name__ == "__main__":
    
    # Use the hard-coded file path
    logs = read_and_parse_logs(LOG_FILE_PATH)
    
    if not logs:
        print("Exiting.")
        sys.exit(1) # Use sys.exit(1) to indicate an error

    # Use the hard-coded event keywords
    events = analyze_logs(logs, EVENT_KEYWORDS)

    print("\n--- Event Correlation Summary ---")
    if not events:
        print("No events found matching the defined keywords.")
    
    # Print the summary, just like your script
    for event_type, event_lines in events.items():
        print(f"\n{event_type} ({len(event_lines)} occurrences):")
        for line in event_lines:
            print(f"  {line}")
