
import os
import smtplib
import ipaddress

from email.mime.text import MIMEText
from elasticsearch import Elasticsearch

# ==========================================
# CONFIGURATION
# ==========================================

ES_HOST = os.getenv("ES_HOST", "http://localhost:9200")
ES_INDEX = os.getenv("ES_INDEX", "auth-logs-final")

SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))

ADMIN_EMAIL = os.getenv("SOAR_ADMIN_EMAIL")
FROM_EMAIL = os.getenv("SOAR_FROM_EMAIL")
APP_PASSWORD = os.getenv("SOAR_EMAIL_APP_PASSWORD")


# ==========================================
# 1) EMAIL NOTIFICATION
# ==========================================

def notify_admin(log):
    """Send an email notification for a HIGH alert."""

    if not all([ADMIN_EMAIL, FROM_EMAIL, APP_PASSWORD]):
        raise RuntimeError(
            "Missing SOAR email configuration. "
            "Set SOAR_ADMIN_EMAIL, SOAR_FROM_EMAIL "
            "and SOAR_EMAIL_APP_PASSWORD."
        )

    body = (
        "CRITICAL ALERT DETECTED BY MINI-SIEM\n\n"
        f"User: {log.get('user', 'Unknown')}\n"
        f"Source IP: {log.get('ip', 'Unknown')}\n"
        f"Reason: {log.get('reason', 'Unknown')}\n"
        f"Risk score: {log.get('final_risk_score', 'N/A')}\n\n"
        "SOAR action: Email notification and "
        "simulated IP blocking."
    )

    msg = MIMEText(body, _charset="utf-8")

    msg["Subject"] = "HIGH Security Alert - Mini-SIEM"
    msg["From"] = FROM_EMAIL
    msg["To"] = ADMIN_EMAIL

    with smtplib.SMTP(
        SMTP_HOST,
        SMTP_PORT,
        timeout=15
    ) as smtp:

        smtp.ehlo()
        smtp.starttls()
        smtp.ehlo()

        smtp.login(FROM_EMAIL, APP_PASSWORD)
        smtp.send_message(msg)

    print("Email notification sent successfully.")


# ==========================================
# 2) IP BLOCKING SIMULATION
# ==========================================

def block_ip(ip):
    """
    Simulate blocking a suspicious public IP.

    No firewall commands are executed.
    Compatible with Windows, Linux and macOS.
    """

    if not ip:
        print("No IP address provided.")
        return False

    try:
        address = ipaddress.ip_address(ip)
    except ValueError:
        print("Invalid IP address.")
        return False

    if not address.is_global:
        print(f"Internal or non-public IP ignored: {address}")
        return False

    print(f"SIMULATION: IP {address} would be blocked.")
    return True


# ==========================================
# 3) PROCESS HIGH ALERTS
# ==========================================

def check_high_alerts():
    """
    Find unprocessed HIGH alerts, send email
    notifications and simulate IP blocking.
    """

    es = Elasticsearch(ES_HOST)

    try:
        results = es.search(
            index=ES_INDEX,
            size=50,
            query={
                "bool": {
                    "filter": [
                        {
                            "term": {
                                "final_alert_level.keyword": "HIGH"
                            }
                        }
                    ],
                    "must_not": [
                        {
                            "exists": {
                                "field": "soar_processed"
                            }
                        }
                    ]
                }
            }
        )

        alerts = results["hits"]["hits"]

        print(
            f"{len(alerts)} new HIGH alerts to process."
        )

        for hit in alerts:
            log = hit["_source"]
            ip = log.get("ip")

            try:
                # Send notification
                notify_admin(log)

                # Simulated response
                block_ip(ip)

                # Mark alert as processed
                es.update(
                    index=ES_INDEX,
                    id=hit["_id"],
                    doc={
                        "soar_processed": True
                    }
                )

                print("Alert successfully processed.\n")

            except Exception as error:
                print(
                    f"Alert {hit['_id']} not processed: "
                    f"{type(error).__name__}: {error}"
                )

    finally:
        es.close()


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":
    check_high_alerts()
