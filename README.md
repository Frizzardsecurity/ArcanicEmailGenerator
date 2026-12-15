# ArcanicEmailGenerator `v1.0.0`


A lightweight Python CLI utility that generates personalized `.eml` draft files from a base email template and a list of recipient addresses. It automatically replaces recipient placeholders and embeds a unique tracking identifier into every generated message.

## Features

- **Template-Based Generation:** Uses a standard `.eml` file as the blueprint for all outgoing drafts.
- **Dynamic Placeholders:** Automatically searches and replaces `{.EMAIL}` and `{.RID}` anywhere in the headers, body, or embedded URLs.
- **Unique ID Assignment:** Generates a distinct identifier for each recipient's `.eml` file for per-recipient URL tracking and auditing. (For now just a sequential number. Will improve this over time... probably.)
- **Batch Output:** Saves all generated `.eml` files cleanly into a specified output directory.

## Usage

```bash
python3 main.py -t <TEMPLATE> -u <USER_LIST> -d <OUTPUT_DIRECTORY>
```

### Command-Line Options

```text
usage: main.py [-h] -t TEMPLATE -u USER_LIST -d OUTPUT_DIRECTORY

Generate personalized .eml files from a template and recipient list.

options:
  -h, --help            show this help message and exit
  -t, --template TEMPLATE
                        .eml template file
  -u, --user-list USER_LIST
                        Line-separated list of target email addresses
  -d, --output-directory OUTPUT_DIRECTORY
                        Name of the directory to store the generated emails
```

## Template Placeholders

Include the following placeholders anywhere inside your `.eml` template (such as the `To:` header, message body, or URL query parameters). The script will replace them for each user in your list:

| Placeholder | Description                                                                                                                                                                 |
| :---------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `{.EMAIL}`  | Replaced with the recipient's email address from the user list.                                                                                                             |
| `{.RID}`    | Replaced with a unique recipient identifier generated for that specific `.eml` file, commonly used as a URL parameter (e.g., `https://example.com/api/status?id=3D{.RID}`). |

### Example Input Files

**`users.txt`** (line-separated email addresses):
```text
alice@example.com
bob@example.com
charlie@example.com
```

**`template.eml`**:
```text
To: {.EMAIL}
From: notifications@example.com
Subject: Action Required: Verify Your Status
Content-Type: text/plain; charset="utf-8"

Hello,

Please review your current status using your unique link below:
https://example.com/api/status?id=3D{.RID}

Best regards,
Admin Team
```

### Example Command

```bash
python3 main.py -t template.eml -u users.txt -d ./generated_drafts
```

## To-Do:

- [ ] **Optional Name Placeholders:** Add support for `{.FIRSTNAME}` and `{.LASTNAME}` variables.
- [ ] **ArcanePhish Integration:** Merge this standalone generation functionality into the larger **ArcanePhish** project.
- [ ] **CSV file output:** Add an output csv file to map unique identifiers to email addresses per batch.
- [ ] **Anti-Clobber:** Add anti-clobber stuff for output files.
