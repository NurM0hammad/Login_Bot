import pyotp
import qrcode
import os

class TOTPSetup:
    """Helper class to generate and manage TOTP secrets"""
    
    @staticmethod
    def generate_secret():
        """Generate a new TOTP secret"""
        return pyotp.random_base32()
    
    @staticmethod
    def get_totp_uri(secret, account_name, issuer_name):
        """Generate TOTP URI for QR code"""
        return pyotp.totp.TOTP(secret).provisioning_uri(
            name=account_name,
            issuer_name=issuer_name
        )
    
    @staticmethod
    def generate_qr(secret, account_name, issuer_name, filename='totp_qr.png'):
        """Generate QR code for TOTP setup"""
        uri = TOTPSetup.get_totp_uri(secret, account_name, issuer_name)
        img = qrcode.make(uri)
        img.save(filename)
        print(f"QR code saved as {filename}")
        return filename
    
    @staticmethod
    def verify_totp(secret, user_code):
        """Verify a TOTP code"""
        totp = pyotp.TOTP(secret)
        return totp.verify(user_code)

# Example usage for TOTP setup
if __name__ == "__main__":
    # Generate new secret for a service
    secret = TOTPSetup.generate_secret()
    print(f"Your TOTP Secret: {secret}")
    
    # Generate QR code for easy scanning
    TOTPSetup.generate_qr(
        secret=secret,
        account_name="user@example.com",
        issuer_name="MyApp",
        filename="myapp_qr.png"
    )
    
    # Test verification
    test_code = input("Enter the code from your authenticator app: ")
    if TOTPSetup.verify_totp(secret, test_code):
        print("✓ TOTP verified successfully!")
    else:
        print("✗ Invalid TOTP code")