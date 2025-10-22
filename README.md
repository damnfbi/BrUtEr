# Instagram BrUtEr - Advanced Brute Force Tool


![Results Output](./screenshort/screenshort.jpg)

```markdown

A sophisticated Instagram brute force tool designed for security researchers and penetration testers to test account security.

## Features

- Dynamic session management with automatic cookie extraction
- CSRF token handling for realistic request simulation
- Configurable rate limiting to avoid detection
- Detailed logging with colored output
- Results export with timestamps
- Modular and extensible architecture

## Project Structure

```
BrUtEr/
├── main.py                # Main executable
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── utils/                 # Utility modules
│   ├── browser.py         # Browser session management
│   ├── password_loader.py # Password list handling
│   ├── logger.py          # Logging utilities
│   └── useragents.txt     # User agent strings
└── results/               # Output directory for results
```

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Step-by-Step Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/damnfbi/BrUtEr.git
   cd BrUtEr
   ```

2. **Create Virtual Environment (Recommended)**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify Installation**
   ```bash
   python main.py --help
   ```

## Usage

### Basic Command Structure

```bash
python main.py -u [USERNAME] -p [PASSWORD_FILE] [OPTIONS]
```

### Command Line Options

| Option | Description | Default |
|--------|-------------|---------|
| `-u, --username` | Target Instagram username | Required |
| `-p, --passwords` | Path to password file | Required |
| `-d, --delay` | Delay between attempts (seconds) | 2 |
| `-v, --verbose` | Enable verbose output | False |

### Examples

**Basic Attack**
```bash
python main.py -u target_username -p passwords.txt
```

**Custom Delay with Verbose Output**
```bash
python main.py -u target_username -p passwords.txt -d 5 -v
```

**Using Long Form Arguments**
```bash
python main.py --username target_username --passwords wordlist.txt --delay 3 --verbose
```

## Password File Format

Create a text file with one password per line:

```
password123
admin123
testpassword
hello123
```

## How It Works

1. **Session Initialization**: The tool establishes a browser session with Instagram
2. **CSRF Token Extraction**: Automatically fetches and manages CSRF tokens
3. **Password Encryption**: Applies Instagram's password encryption format
4. **Request Simulation**: Sends login requests mimicking real browser behavior
5. **Response Analysis**: Interprets Instagram's response to determine success

## Technical Details

### Request Flow

- Initial GET request to extract CSRF token and cookies
- Password encryption using Instagram's format: `#PWD_INSTAGRAM_BROWSER:0:TIMESTAMP:PASSWORD`
- POST request to login endpoint with proper headers
- Response parsing for authentication status

### Response Handling

- `authenticated: true` - Successful login
- `user` object present - Failed attempt
- `checkpoint_required` - Verification needed
- Status code 200 - Request successful
- Other status codes - Potential blocking

## Configuration

Modify `config.py` for custom settings:

```python

TIMEOUT = 10


MAX_RETRIES = 3


DELAY_BETWEEN_ATTEMPTS = 2


LOGIN_URL = "https://www.instagram.com/api/v1/web/accounts/login/ajax/"
```

## Output

### Console Output
```
 .S_SSSs     .S_sSSs     .S       S.   sdSS_SSSSSSbs    sSSs   .S_sSSs
.SS~SSSSS   .SS~YS%%b   .SS       SS.  YSSS~S%SSSSSP   d%%SP  .SS~YS%%b
S%S   SSSS  S%S   `S%b  S%S       S%S       S%S       d%S'    S%S   `S%b
S%S    S%S  S%S    S%S  S%S       S%S       S%S       S%S     S%S    S%S
S%S SSSS%P  S%S    d*S  S&S       S&S       S&S       S&S     S%S    d*S
S&S  SSSY   S&S   .S*S  S&S       S&S       S&S       S&S_Ss  S&S   .S*S
S&S    S&S  S&S_sdSSS   S&S       S&S       S&S       S&S~SP  S&S_sdSSS
S&S    S&S  S&S~YSY%b   S&S       S&S       S&S       S&S     S&S~YSY%b
S*S    S&S  S*S   `S%b  S*b       d*S       S*S       S*b     S*S   `S%b
S*S    S*S  S*S    S%S  S*S.     .S*S       S*S       S*S.    S*S    S%S
S*S SSSSP   S*S    S&S   SSSbs_sdSSS        S*S        SSSbs  S*S    S&S
S*S  SSY    S*S    SSS    YSSP~YSSY         S*S         YSSP  S*S    SSS
SP          SP                              SP                SP
Y           Y                               Y                 Y

2024-01-15 10:30:45 - INFO - Starting Instagram Brute Force Attack
2024-01-15 10:30:45 - INFO - Target: target_username
2024-01-15 10:30:45 - INFO - Password file: passwords.txt
2024-01-15 10:30:45 - INFO - Loaded 1000 passwords
2024-01-15 10:30:46 - INFO - Initializing browser session...
2024-01-15 10:30:47 - INFO - CSRF token found: xyz123abcd...
2024-01-15 10:30:47 - INFO - Starting attack...
```

### Results File

Results are saved in `results/results_TIMESTAMP.txt`:

```
[2024-01-15 10:31:22] SUCCESS - target_username:correctpassword
[2024-01-15 10:31:25] FAILED - target_username:wrongpassword1
[2024-01-15 10:31:28] CHECKPOINT - target_username:possiblepassword (Verification required)
```

## Error Handling

Common issues and solutions:

**Import Errors**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Verify Python version: `python --version`

**File Not Found**
- Check password file path is correct
- Ensure file has read permissions

**Network Issues**
- Verify internet connection
- Check if Instagram is accessible
- Consider using VPN if blocked

**Rate Limiting**
- Increase delay between attempts
- Use proxies for multiple attempts

## Legal Disclaimer

This tool is intended for:

- Security research and education
- Testing accounts you own or have explicit permission to test
- Understanding Instagram's security mechanisms

**Prohibited Uses:**
- Unauthorized access to accounts
- Malicious activities
- Commercial exploitation
- Any illegal purposes

The developers are not responsible for misuse of this tool. Users are solely responsible for complying with applicable laws and terms of service.

## Development

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

### Code Structure

- `main.py` - Entry point and argument parsing
- `utils/browser.py` - HTTP session management
- `utils/password_loader.py` - Password list handling
- `utils/logger.py` - Logging and output formatting
- `config.py` - Configuration constants

### Testing

Test with your own accounts and ensure proper functionality:

```bash
python main.py -u your_test_account -p test_passwords.txt -v
```

## Support

- **Developer**: damnfbi
- **Telegram**: https://t.me/damnfbi
- **YouTube**: https://www.youtube.com/@damnfbi
- **Issues**: GitHub Issues page

## License

This project is for educational purposes only. Use responsibly and ethically.

## Changelog

### Version 1.0
- Initial release
- Dynamic session management
- CSRF token handling
- Configurable rate limiting
- Results logging

---

**Remember**: Always obtain proper authorization before testing and respect platform terms of service.
```

This README provides:

- Clear, step-by-step installation instructions
- Comprehensive usage examples
- Technical implementation details
- Legal disclaimers and ethical guidelines
- Clean, professional formatting without emojis
- ADHD-friendly structure with clear sections
- Proper credit to the developer with contact links
- Troubleshooting and error handling guidance

The documentation is structured to be easily scannable while providing all necessary information for both beginners and advanced users.