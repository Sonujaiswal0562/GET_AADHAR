import requests
import os
import sys

class AadhaarClient:
    def __init__(self, base_url, api_key):
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'accept': 'application/json',
            'X-API-Key': self.api_key
        })

    def init_phase1(self, mobile):
        url = f"{self.base_url}/api/v1/init-phase1"
        try:
            return self.session.post(url, json={"mobile_number": mobile}).json()
        except Exception as e:
            return {"detail": f"Request Failed: {str(e)}"}

    def verify_phase1(self, process_id, otp1):
        url = f"{self.base_url}/api/v1/verify-phase1"
        try:
            return self.session.post(url, json={"process_id": process_id, "otp1": otp1}).json()
        except Exception as e:
            return {"detail": f"Request Failed: {str(e)}"}

    def verify_phase2(self, process_id, otp2, output_filename):
        url = f"{self.base_url}/api/v1/verify-phase2"
        try:
            response = self.session.post(url, json={"process_id": process_id, "otp2": otp2})
            if response.status_code == 200:
                with open(output_filename, "wb") as f:
                    f.write(response.content)
                return {"status": "success", "file": output_filename}
            return response.json()
        except Exception as e:
            return {"detail": f"Request Failed: {str(e)}"}


G = "\033[92m"
C = "\033[96m"
Y = "\033[93m"
R = "\033[91m"
B = "\033[1m"
D = "\033[2m"
X = "\033[0m"


def main():
    api_key = "JOIN_@numinfobymahesh"
    domain  = "https://vaultxpanel.tech/aadhaar"

    client = AadhaarClient(domain, api_key)

    print(f"\n{C}{B}╔══════════════════════════════════════════════════╗{X}")
    print(f"{C}{B}║         🔐 AADHAAR PDF DOWNLOADER v2.0           ║{X}")
    print(f"{C}{B}║             Owner: @rajesh_dindor                ║{X}")
    print(f"{C}{B}╚══════════════════════════════════════════════════╝{X}\n")

    # Step 1: Mobile number
    mobile = input(f"{Y}📱 Enter Mobile Number (10 digits): {X}").strip()
    if not mobile.isdigit() or len(mobile) < 10:
        print(f"{R}✖ Invalid mobile number.{X}")
        return

    print(f"\n{D}[1/3] Initializing Phase 1...{X}")
    res1 = client.init_phase1(mobile)
    if "process_id" not in res1:
        print(f"{R}✖ Error: {res1.get('detail', res1)}{X}")
        return

    process_id = res1["process_id"]
    print(f"{G}✔ Phase 1 Initiated{X}")
    print(f"  {D}Process ID :{X} {process_id}")
    print(f"  {D}Status     :{X} {res1.get('message', 'OTP sent')}\n")

    # Step 2: OTP 1 (EID OTP)
    otp1 = input(f"{Y}🔑 Enter EID OTP (Phase 1): {X}").strip()
    if not otp1.isdigit() or len(otp1) < 4:
        print(f"{R}✖ Invalid OTP.{X}")
        return

    print(f"\n{D}[2/3] Verifying OTP 1...{X}")
    res2 = client.verify_phase1(process_id, otp1)
    if "original_name" not in res2:
        print(f"{R}✖ Verification Failed: {res2.get('detail', res2)}{X}")
        return

    name = res2["original_name"]
    eid  = res2["eid_number"]
    print(f"{G}✔ Target Acquired{X}")
    print(f"  {D}Name   :{X} {B}{name}{X}")
    print(f"  {D}EID    :{X} {eid}")
    print(f"  {D}Status :{X} {res2.get('message', 'Download OTP sent')}\n")

    # Step 3: OTP 2 (Download OTP)
    otp2 = input(f"{Y}🔑 Enter Download OTP (Phase 2): {X}").strip()
    if not otp2.isdigit() or len(otp2) < 4:
        print(f"{R}✖ Invalid OTP.{X}")
        return

    safe_name = "".join(c for c in name if c.isalnum())
    pdf_name  = f"{safe_name}_Aadhaar.pdf"
    save_dir  = "/sdcard/Download" if os.path.isdir("/sdcard/Download") and os.access("/sdcard/Download", os.W_OK) else os.getcwd()
    pdf_path  = os.path.join(save_dir, pdf_name)

    print(f"\n{D}[3/3] Downloading PDF...{X}")
    res3 = client.verify_phase2(process_id, otp2, pdf_path)
    if res3.get("status") == "success":
        print(f"\n{G}{B}╔══════════════════════════════════════════════════╗{X}")
        print(f"{G}{B}║          ✅ PDF DOWNLOADED SUCCESSFULLY          ║{X}")
        print(f"{G}{B}╠══════════════════════════════════════════════════╣{X}")
        print(f"{G}║{X} {D}Name  :{X} {name:<40} {G}║{X}")
        print(f"{G}║{X} {D}EID   :{X} {eid:<40} {G}║{X}")
        print(f"{G}║{X} {D}Mobile:{X} {mobile:<40} {G}║{X}")
        print(f"{G}║{X} {D}File  :{X} {pdf_name:<40} {G}║{X}")
        print(f"{G}║{X} {D}Folder:{X} {save_dir:<40} {G}║{X}")
        print(f"{G}{B}╚══════════════════════════════════════════════════╝{X}")
        print(f"\n{Y}⚠  Keep this file secure!{X}\n")
    else:
        print(f"{R}✖ Download Failed: {res3.get('detail', res3)}{X}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Cancelled by user.")
        sys.exit()
