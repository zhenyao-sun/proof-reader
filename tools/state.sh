#!/bin/bash
#
# Proofreading Session State Manager (Fixed for Project-Local State)
#
# Manages the state JSON file for proof-reader workflow.
# Tracks current line, state machine status, and waiting state.
#
# Usage:
#   bash tools/state.sh init <tex_file>
#   bash tools/state.sh update <key> <value>
#   bash tools/state.sh get <key>
#   bash tools/state.sh close
#   bash tools/state.sh status
#

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE_FILE="$SCRIPT_DIR/state.template.json"

# Function to get project-local state file path
get_state_file() {
    local tex_file="$1"
    local tex_dir="$(dirname "$tex_file")"
    local state_dir="$tex_dir/.proofreading"
    echo "$state_dir/state.json"
}

case "$1" in
    init)
        TEX_FILE="$2"
        if [ -z "$TEX_FILE" ]; then
            echo "Error: Usage: state.sh init <tex_file>"
            exit 1
        fi

        # Resolve absolute path for TEX_FILE
        TEX_FILE="$(cd "$(dirname "$TEX_FILE")" && pwd)/$(basename "$TEX_FILE")"
        
        STATE_FILE="$(get_state_file "$TEX_FILE")"
        STATE_DIR="$(dirname "$STATE_FILE")"
        
        SESSION_ID="$(date +%Y%m%d-%H%M%S)-proofread"
        PDF_FILE="${TEX_FILE%.tex}.pdf"
        TIMESTAMP=$(date -u +%Y-%m-%dT%H:%M:%SZ)

        # Create state directory
        mkdir -p "$STATE_DIR"

        # Copy template or create new
        if [ -f "$TEMPLATE_FILE" ]; then
            cp "$TEMPLATE_FILE" "$STATE_FILE"
        else
            cat > "$STATE_FILE" << EOF
{
    "active": false,
    "session_id": "",
    "tex_file": "",
    "pdf_file": "",
    "current_line": null,
    "state": "IDLE",
    "last_assessment": "",
    "timestamp": "",
    "sentences_processed": 0,
    "waiting_for_confirmation": false
}
EOF
        fi

        # Update with session info
        python3 << PYTHON
import json
with open('$STATE_FILE', 'r') as f:
    data = json.load(f)
data['active'] = True
data['session_id'] = '$SESSION_ID'
data['tex_file'] = '$TEX_FILE'
data['pdf_file'] = '$PDF_FILE'
data['timestamp'] = '$TIMESTAMP'
data['state'] = 'IDLE'
data['current_line'] = None
data['waiting_for_confirmation'] = False
with open('$STATE_FILE', 'w') as f:
    json.dump(data, f, indent=4)
PYTHON

        echo "✅ Proofreading session initialized: $SESSION_ID"
        echo "   TeX file: $TEX_FILE"
        echo "   PDF file: $PDF_FILE"
        echo "   State file: $STATE_FILE"
        ;;

    update)
        TEX_FILE="$2"
        KEY="$3"
        VALUE="$4"
        if [ -z "$TEX_FILE" ] || [ -z "$KEY" ] || [ -z "$VALUE" ]; then
            echo "Error: Usage: state.sh update <tex_file> <key> <value>"
            exit 1
        fi

        # Resolve absolute path for TEX_FILE
        TEX_FILE="$(cd "$(dirname "$TEX_FILE")" && pwd)/$(basename "$TEX_FILE")"
        STATE_FILE="$(get_state_file "$TEX_FILE")"

        if [ ! -f "$STATE_FILE" ]; then
            echo "Error: No active session. Run 'state.sh init' first."
            exit 1
        fi

        python3 << PYTHON
import json
with open('$STATE_FILE', 'r') as f:
    data = json.load(f)

# Parse the key path (supports nested keys)
keys = '$KEY'.split('.')
value = '$VALUE'

# Convert value types
if value.lower() == 'true':
    value = True
elif value.lower() == 'false':
    value = False
elif value.isdigit():
    value = int(value)
elif value == 'null':
    value = None

# Navigate to the nested key
current = data
for k in keys[:-1]:
    current = current[k]
current[keys[-1]] = value

# Update timestamp
import datetime
data['timestamp'] = datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')

with open('$STATE_FILE', 'w') as f:
    json.dump(data, f, indent=4)
PYTHON

        echo "✅ Updated: $KEY = $VALUE"
        ;;

    get)
        TEX_FILE="$2"
        KEY="$3"
        if [ -z "$TEX_FILE" ] || [ -z "$KEY" ]; then
            echo "Error: Usage: state.sh get <tex_file> <key>"
            exit 1
        fi

        # Resolve absolute path for TEX_FILE
        TEX_FILE="$(cd "$(dirname "$TEX_FILE")" && pwd)/$(basename "$TEX_FILE")"
        STATE_FILE="$(get_state_file "$TEX_FILE")"

        if [ ! -f "$STATE_FILE" ]; then
            echo "No active session"
            exit 1
        fi

        python3 << PYTHON
import json
with open('$STATE_FILE', 'r') as f:
    data = json.load(f)

keys = '$KEY'.split('.')
current = data
for k in keys:
    current = current.get(k, None)
    if current is None:
        break

if current is not None:
    print(current)
PYTHON
        ;;

    close)
        TEX_FILE="$2"
        if [ -z "$TEX_FILE" ]; then
            echo "Error: Usage: state.sh close <tex_file>"
            exit 1
        fi

        # Resolve absolute path for TEX_FILE
        TEX_FILE="$(cd "$(dirname "$TEX_FILE")" && pwd)/$(basename "$TEX_FILE")"
        STATE_FILE="$(get_state_file "$TEX_FILE")"

        if [ -f "$STATE_FILE" ]; then
            python3 << PYTHON
import json
import datetime
with open('$STATE_FILE', 'r') as f:
    data = json.load(f)
data['active'] = False
data['state'] = 'COMPLETE'
data['end_time'] = datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
with open('$STATE_FILE', 'w') as f:
    json.dump(data, f, indent=4)
PYTHON
            echo "✅ Proofreading session closed"
        else
            echo "No active session to close"
        fi
        ;;

    status)
        TEX_FILE="$2"
        if [ -z "$TEX_FILE" ]; then
            echo "Error: Usage: state.sh status <tex_file>"
            exit 1
        fi

        # Resolve absolute path for TEX_FILE
        TEX_FILE="$(cd "$(dirname "$TEX_FILE")" && pwd)/$(basename "$TEX_FILE")"
        STATE_FILE="$(get_state_file "$TEX_FILE")"

        if [ -f "$STATE_FILE" ]; then
            cat "$STATE_FILE"
        else
            echo "No active proofreading session"
        fi
        ;;

    *)
        echo "Usage: state.sh {init|update|get|close|status}"
        echo ""
        echo "Commands:"
        echo "  init <tex_file>     Initialize new proofreading session"
        echo "  update <tex_file> <key> <val>  Update state value"
        echo "  get <tex_file> <key>           Get state value"
        echo "  close <tex_file>               Close session"
        echo "  status <tex_file>              Show full state"
        exit 1
        ;;
esac