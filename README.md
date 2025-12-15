# Simple Reverse Shell

This is a simple reverse shell setup for remote command execution using sockets. The server listens for connections, receives commands from clients, executes them locally, and sends the output back. The IP and port are obfuscated using XOR encryption and Base64 encoding.

## Files

- **`run.py`**: The server script. It binds to the decrypted HOST:PORT, listens for client connections, and executes received commands using `subprocess`. It hides the console window on Windows.
- **`encoder.py`**: A utility script to encrypt the IP address and port using XOR with a key and Base64 encoding. Run this to generate the encrypted strings for `run.py`.
- **`testing.py`**: The client script. Connects to the server and allows interactive command input/output.

## Setup

1. **Encrypt IP and Port**:
   - Edit `encoder.py` to set your desired `ip` and `port` (e.g., `"127.0.0.1"` and `"4455"`).
   - Run `encoder.py` (e.g., `python encoder.py`). It will print the encrypted Base64 strings.

2. **Update Server**:
   - In `run.py`, replace the empty strings in `ENCRYPTED_HOST` and `ENCRYPTED_PORT` with the output from `encoder.py`.
   - Example:
     ```python
     ENCRYPTED_HOST = base64.b64decode("aWpvdmh2aHZp")  # From encoder.py output
     ENCRYPTED_PORT = base64.b64decode("bGxtbQ==")      # From encoder.py output
     ```

3. **Run the Server**:
   - Execute `run.py` (e.g., `python run.py`). It will start listening and hide the console window.

4. **Run the Client**:
   - Execute `testing.py` (e.g., `python testing.py`) in another terminal or on another machine (update HOST in `testing.py` if needed).
   - Enter commands interactively. Type `exit` or `quit` to close the connection.

## Example Usage

- **Server Side**:
  ```
  python run.py
  Server listening on 127.0.0.1:4455
  Connected by ('127.0.0.1', 12345)
  ```

- **Client Side**:
  ```
  python testing.py
  Command: dir
  [output of dir command]
  Command: echo Hello
  Hello
  Command: exit
  ```

## Notes

- The server handles one connection at a time but loops to accept new ones after closure.
- Commands are executed with `shell=True`, so shell commands work (e.g., `dir` on Windows).
- For remote use, change the IP in `encoder.py` to the server's public IP and ensure firewall allows the port.
- **Security Warning**: This allows arbitrary command execution. Use only in controlled environments and never expose to untrusted networks.

## Converting to Executable (.exe)

To create standalone executables from the Python scripts (useful for distribution without requiring Python on the target machine):

1. **Install PyInstaller**:
   ```
   pip install pyinstaller
   ```

2. **Convert Server (`run.py`)**:
   ```
   pyinstaller --onefile --noconsole run.py
   ```
   - `--onefile`: Creates a single .exe file.
   - `--noconsole`: Hides the console window (the script already handles this, but this ensures it).

3. **Convert Client (`testing.py`)**:
   ```
   pyinstaller --onefile testing.py
   ```

4. The generated .exe files will be in the `dist` folder. You can run them directly (e.g., `run.exe` for the server, `testing.exe` for the client).

**Notes**:
- PyInstaller bundles the Python interpreter and dependencies automatically.
- Test the .exe on the target system to ensure it works.
- For cross-platform, build on the target OS (e.g., Windows for .exe).</content>
