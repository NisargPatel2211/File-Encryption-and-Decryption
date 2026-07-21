# Sample Files — Testing the Encryption Script

This folder includes two sample files you can use to quickly try out `File_Encryption_and_Decryption.py` without needing to create your own test data.

## Files

| File          | Description                                                                 |
|---------------|-------------------------------------------------------------------------------|
| `secret.key`  | A pre-generated Fernet key. Place this in the same folder as the script so it skips key generation and uses this key directly. |
| `test.txt`    | A small sample text file (`hi i am hello`) to encrypt/decrypt.               |

## How to Use Them

1. Copy `secret.key`, `test.txt`, and `File_Encryption_and_Decryption.py` into the same folder.
2. Run the script:
   ```bash
   python File_Encryption_and_Decryption.py
   ```
   Since `secret.key` already exists, the script will reuse it instead of generating a new one.
3. **Encrypt the sample file:**
   ```
   Enter E to encrypt or D to decrypt the file: E
   Enter the file name to encrypt (including extension): test.txt
   File encrypted successfully
   ```
   `test.txt` now contains encrypted (unreadable) content.
4. **Decrypt it back:**
   ```
   Enter E to encrypt or D to decrypt the file: D
   Enter the file name to decrypt (including extension): test.txt
   File decrypted successfully
   ```
   `test.txt` should now be restored to its original content: `hi i am hello`.

## Notes

- Since `test.txt` is modified in place, you can repeat step 3 and 4 as many times as you like to test the round trip.
- If you want to keep the original `test.txt` untouched, make a backup copy before encrypting.
- Do not use this specific `secret.key` for anything sensitive — it's a shared sample key meant only for testing.
