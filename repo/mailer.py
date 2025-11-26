from flask import Flask, request, jsonify
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import base64
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time

app = Flask(__name__)

# AES Decryption function
def aesDecrypt(encryptedData, key, iv):
    # Convert the hex-encoded IV and encrypted data back to bytes
    iv = bytes.fromhex(iv)
    encrypted_data = bytes.fromhex(encryptedData)
    
    # Decrypt the data using AES CBC mode
    decipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = decipher.decrypt(encrypted_data)
    
    # Remove padding after decryption
    try:
        decrypted = unpad(decrypted, AES.block_size)
    except ValueError:
        raise ValueError("Incorrect padding or invalid data")
    
    return decrypted.decode('utf-8')

# Function to send email via Gmail
def send_email(subject, body, sender_email, recipient_email, password):
    try:
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'plain'))

        # Setup Gmail SMTP server and send email
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, password)
            server.sendmail(sender_email, recipient_email, msg.as_string())

        print("Email sent successfully!")

    except Exception as e:
        print(f"Error sending email: {e}")

@app.route('/decrypt-and-send', methods=['POST'])
def decrypt_and_send():
    try:
        # Retrieve the data from the POST request
        data = request.get_json()
        encrypted_data = data['encryptedData']
        key = bytes.fromhex(data['key'])  # The AES key used for encryption
        iv = data['iv']  # The initialization vector used for encryption (hex-encoded)
        sender_email = 'safe.msec@gmail.com'
        recipient_email = 'srihari12b326@gmail.com'
        password = 'tnky ylyl hhdx kyax'

        # Decrypt the message
        decrypted_message = aesDecrypt(encrypted_data, key, iv)

        # Add timestamp to the message
        timestamp = time.strftime('%Y-%m-%d %H:%M:%S')
        message_with_timestamp = f"Decrypted Message: {decrypted_message}\nTimestamp: {timestamp}"

        # Send the decrypted message via email
        send_email("Decrypted Message", message_with_timestamp, sender_email, recipient_email, password)

        return jsonify({"status": "success", "message": "Email sent successfully!"}), 200

    except Exception as e:
        print(str(e))
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=4069)
