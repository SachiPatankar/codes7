import re
import email
from email.parser import HeaderParser
from datetime import datetime

def analyze_email_header(raw_email_text):
    """
    Parses a raw email string and prints an analysis of its headers
    for forensic investigation.
    """
    
    print(f"--- DEBUG: Received text with length: {len(str(raw_email_text))} ---")
    
    # Use HeaderParser to parse the email text
    parser = HeaderParser()
    headers = parser.parsestr(raw_email_text)

    print("=" * 30)
    print("  Email Header Analysis Report")
    print("=" * 30)

    # --- Basic Information ---
    print("\n[+] Basic Information:")
    print(f"  Subject: {headers.get('Subject', 'N/A')}")
    print(f"  From: {headers.get('From', 'N/A')}")
    print(f"  To: {headers.get('To', 'N/A')}")
    print(f"  Date: {headers.get('Date', 'N/A')}")

    # --- Authentication Results (Crucial for anti-spoofing) ---
    print("\n[+] Authentication Results (SPF, DKIM, DMARC):")
    auth_results = headers.get('Authentication-Results', 'N/A')
    print(f"  Raw Auth: {auth_results}")

    if auth_results != 'N/A':
        # Check for SPF
        if 'spf=pass' in auth_results:
            print("  - SPF: PASS (Server is authorized to send for this domain)")
        elif 'spf=fail' in auth_results:
            print("  - SPF: FAIL (Server is NOT authorized - Potential Spoofing!)")
        else:
            print("  - SPF: NEUTRAL/NOT FOUND (Check details)")

        # Check for DKIM
        if 'dkim=pass' in auth_results:
            print("  - DKIM: PASS (Email signature is valid)")
        elif 'dkim=fail' in auth_results:
            print("  - DKIM: FAIL (Email signature is invalid - Potential Tampering!)")
        else:
            print("  - DKIM: NOT FOUND (Email was not signed with DKIM)")

        # Check for DMARC
        if 'dmarc=pass' in auth_results:
            print("  - DMARC: PASS (Email aligns with domain policy)")
        elif 'dmarc=fail' in auth_results:
            print("  - DMARC: FAIL (Email failed SPF/DKIM alignment - High chance of spoofing!)")
        else:
            print("  - DMARC: NOT FOUND (No DMARC policy or not checked)")

    # --- Message Path (Trace Route) ---
    print("\n[+] Message Path (Read from BOTTOM to TOP):")
    
    # Regex to find IP addresses (v4 and v6)
    ip_regex = r'(\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b|\[[0-9a-fA-F:]+\])'
    
    # 'Received' headers are stored as a list, with the most recent (destination) at the top
    received_headers = headers.get_all('Received', [])
    
    if not received_headers:
        print("  No 'Received' headers found.")
        return

    # We iterate in reverse to show the path from sender to receiver
    for i, header in enumerate(reversed(received_headers)):
        header_text = header.replace('\n', ' ').replace('\t', ' ')
        
        print(f"\n  --- Hop {i+1} (Origin) ---")
        
        # Extract 'from' and 'by' clauses
        from_server = re.search(r'from\s+([^\s]+)', header_text)
        by_server = re.search(r'by\s+([^\s]+)', header_text)
        
        if from_server:
            print(f"    From Server: {from_server.group(1)}")
        if by_server:
            print(f"    By Server:   {by_server.group(1)}")

        # Extract IPs
        ips_found = re.findall(ip_regex, header_text)
        if ips_found:
            print(f"    IPs Found:   {', '.join(ips_found)}")
        
        # Extract timestamp
        timestamp = re.search(r';\s*(.*)$', header_text, re.IGNORECASE)
        if timestamp and any(char.isdigit() for char in timestamp.group(1)):
             # Clean up the timestamp part
            clean_time = timestamp.group(1).strip()
            # Try to parse with standard format
            try:
                # Example: 'Thu, 26 Oct 2025 13:54:00 +0000 (UTC)'
                dt = email.utils.parsedate_to_datetime(clean_time)
                print(f"    Timestamp:   {dt.isoformat()}")
            except Exception:
                # Fallback for non-standard formats
                print(f"    Timestamp:   {clean_time}")
        
    print("\n" + "=" * 30)
    print("  End of Report")
    print("=" * 30)


# --- Example Usage ---

# This is a sample raw email header.
# To get this from your email (e.g., Gmail, Outlook):
# 1. Open the email.
# 2. Find the "More" or "..." menu.
# 3. Select "Show original" or "View message source".
# 4. Copy the entire text and paste it here.

sample_email_text = """Delivered-To: sachipatankar19@gmail.com
Received: by 2002:a17:907:1c93:b0:b54:45ee:eb84 with SMTP id nb19csp5557306ejc;
        Thu, 16 Oct 2025 23:26:23 -0700 (PDT)
X-Google-Smtp-Source: AGHT+IFDL/IIfTK7sYPFZWzx5Ywb+yrx4R/zBozQzCtW1hmRmv4yJVmKaHuhRgZc98vo6ZTwnMJs
X-Received: by 2002:a05:6a00:2e2a:b0:772:2988:31d8 with SMTP id d2e1a72fcca58-7a21f831f15mr3405131b3a.2.1760682382762;
        Thu, 16 Oct 2025 23:26:22 -0700 (PDT)
ARC-Seal: i=1; a=rsa-sha256; t=1760682382; cv=none;
        d=google.com; s=arc-20240605;
        b=UxRhrhcwYMXVyHVMQ35j2nSiRhl5L97w85rHT10u6bO0WJjozJy8X6/CrBksKI+hHr
         ruUCrv9WKe9Ixg8W3xzb8XxC3D1zROf8QQHrG5B97d+bwtVvrPiBmv68TesYm9XyJ0BS
         gNLEJ9+eJcwNfBwxs4PykVYU/2X8VA+Ltqb9d4ssrljLQMUdgkyuJe0ukK92BoTzbBRu
         F2QiN+my2Nxbb7jRcpac80FL2KpgBoorj0yyLOWXBo+Xpl0jEnrOv0AT2ZGCgtiSvpqH
         9VHedrO6CNaSAAcqcCpFDufXV/djvJ0qsZQ3vzMkx2GSJEAWOs9viTCd+96SIbDevBoF
         evsw==
ARC-Message-Signature: i=1; a=rsa-sha256; c=relaxed/relaxed; d=google.com; s=arc-20240605;
        h=feedback-id:date:message-id:mime-version:subject:to:reply-to:from
         :dkim-signature:dkim-signature;
        bh=0TGdsLj/NZg/26FoNI6Os9yDvDogO6suajC+SOPXeyU=;
        fh=Tb6McClNpHE88EX1qXEzV616qBa8sTk7n8/LQE6XBDg=;
        b=dxKHPpTCq4tqP2PBsMTVywcx/QmyH1WjP0ZZ86AienOkW9L5UXaJiAbdH7TJ5QHGfK
         pwrjPsulCZ0ydpvKjZKZ8B/WhKDnyjVDl0L0fx2MVbwR6GtaStymVdSv635BVQr2F6l0
         Kq7DUtYUuUTb71gIwoCM87G5fWAkctrEnXHZuYWnSI5ux1L01DLCXWLjc/IyWzqAxR+Q
         pYIX/OyugPAb0RdUUfgEwU00hLeHliDwXH7tyT7VrgCp2o4NcaYYT+5wSaWQfKmg6I4/
         Sh+sk8MHPGl412V54vJn6yKhaEhB83EEK1/bZp8Dmc9uHP/WXToMBGOrk5hFFeIR52PS
         TIHQ==;
        dara=google.com
ARC-Authentication-Results: i=1; mx.google.com;
       dkim=pass header.i=@vercel.com header.s=pfjykxhbqgiztpb5slbqcxhyhjqr3nva header.b=AMKZClzc;
       dkim=pass header.i=@amazonses.com header.s=gdwg2y3kokkkj5a55z2ilkup5wp5hhxx header.b=i+w+YQWg;
       spf=pass (google.com: domain of 01010199f0d913d4-770dc5cb-8275-4447-8561-be65aa89758f-000000@mail.vercel.com designates 23.251.237.243 as permitted sender) smtp.mailfrom=01010199f0d913d4-770dc5cb-8275-4447-8561-be65aa89758f-000000@mail.vercel.com;
       dmarc=pass (p=QUARANTINE sp=QUARANTINE dis=NONE) header.from=vercel.com
Return-Path: <01010199f0d913d4-770dc5cb-8275-4447-8561-be65aa89758f-000000@mail.vercel.com>
Received: from e237-243.smtp-out.us-west-2.amazonses.com (e237-243.smtp-out.us-west-2.amazonses.com. [23.251.237.243])
        by mx.google.com with ESMTPS id d2e1a72fcca58-7992e25f148si12938921b3a.857.2025.10.16.23.26.22
        for <sachipatankar19@gmail.com>
        (version=TLS1_3 cipher=TLS_AES_128_GCM_SHA256 bits=128/128);
        Thu, 16 Oct 2025 23:26:22 -0700 (PDT)
Received-SPF: pass (google.com: domain of 01010199f0d913d4-770dc5cb-8275-4447-8561-be65aa89758f-000000@mail.vercel.com designates 23.251.237.243 as permitted sender) client-ip=23.251.237.243;
Authentication-Results: mx.google.com;
       dkim=pass header.i=@vercel.com header.s=pfjykxhbqgiztpb5slbqcxhyhjqr3nva header.b=AMKZClzc;
       dkim=pass header.i=@amazonses.com header.s=gdwg2y3kokkkj5a55z2ilkup5wp5hhxx header.b=i+w+YQWg;
       spf=pass (google.com: domain of 01010199f0d913d4-770dc5cb-8275-4447-8561-be65aa89758f-000000@mail.vercel.com designates 23.251.237.243 as permitted sender) smtp.mailfrom=01010199f0d913d4-770dc5cb-8275-4447-8561-be65aa89758f-000000@mail.vercel.com;
       dmarc=pass (p=QUARANTINE sp=QUARANTINE dis=NONE) header.from=vercel.com
DKIM-Signature: v=1; a=rsa-sha256; q=dns/txt; c=relaxed/simple; s=pfjykxhbqgiztpb5slbqcxhyhjqr3nva; d=vercel.com; t=1760682382; h=From:Reply-To:To:Subject:MIME-Version:Content-Type:Message-ID:Date; bh=gQwlVGjv7dSX5MElsMgRLV5nhVmS+IceXpZDTXzffac=; b=AMKZClzcO58vkVQ+bC9Io2LgsM2TjH4Fr8CTlBxyEzoXFXXMorWMGB06iIgDWSrB CgjUVABYOFzDgFSIxfnuZYq29xtNS0LZSIIrqD1kfGMpevsd5NIFljcuCQtHvIkoz/d t7KECthcW5CMXC5J8DCISbaqQGlmTcNyEcnLjlPDK7Yo1C1jsvpNA26RnQTqtztUCuC FeKlcFc/fpU6T10GtJAVpyHXo+fxBjqutBjeS9aN0bqZKIFjRCC8wF79aXLi8bIpG82 FEh29VJPWIBd/TH5zFJNIFsdHmXiHHA2NPt9IrXFoQVFZNhy/o94GkzWM5t59xKffcm 0wlC1z0FNg==
DKIM-Signature: v=1; a=rsa-sha256; q=dns/txt; c=relaxed/simple; s=gdwg2y3kokkkj5a55z2ilkup5wp5hhxx; d=amazonses.com; t=1760682382; h=From:Reply-To:To:Subject:MIME-Version:Content-Type:Message-ID:Date:Feedback-ID; bh=gQwlVGjv7dSX5MElsMgRLV5nhVmS+IceXpZDTXzffac=; b=i+w+YQWgvsDiwoJ6PUv9q/ViAbWZohBsVXxn4nMoM1Yaja53r5tvwZONRAyrrcAv BtUO2m/e20/dXdgD0gNBqnFyVcH8nTppmfWOZkBfGjDDlKamDdMXXfOS85kROwMg42t xADHD/5EHRko47SxU0Mus7VtDDaeAIpggS1j03mY=
From: Vercel <system@vercel.com>
Reply-To: no-reply@vercel.com
To: sachipatankar19@gmail.com
Subject: Another account has taken ownership of your team's (Sachi Patankar's projects) domain edc.pict.edu
MIME-Version: 1.0
Content-Type: multipart/alternative; boundary="----=_Part_707696_1837884070.1760682382293"
Message-ID: <01010199f0d913d4-770dc5cb-8275-4447-8561-be65aa89758f-000000@us-west-2.amazonses.com>
Date: Fri, 17 Oct 2025 06:26:22 +0000
Feedback-ID: ::1.us-west-2.FoOqCThWXVf6UxtlBCXjpN6DawGbMccagHDueWriYXM=:AmazonSES
X-SES-Outgoing: 2025.10.17-23.251.237.243

------=_Part_707696_1837884070.1760682382293
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 7bit


Hi sachipatankar,

Another Vercel account has taken ownership of edc.pict.edu. Previously, your Team (Sachi Patankar's projects) had added the domain to the project edc on Vercel, but you no longer have access to it.

If you are aware of another account using this domain, then no action is required. Otherwise, please talk to a Support Team member.
Thank you.
--------------------------------------
Vercel Inc. - https://vercel.com
If you'd like to talk to a Support Team member, visit https://vercel.com/help.

------=_Part_707696_1837884070.1760682382293
Content-Type: text/html; charset=UTF-8
Content-Transfer-Encoding: 7bit


<table width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100% !important;">
  <tr><td align="center">
<table style="; border:1px solid #eaeaea;border-radius:5px;margin:40px 0;" width="600" border="0" cellspacing="0" cellpadding="40">
  <tr><td align="center"><div style="font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;Roboto&quot;, &quot;Oxygen&quot;, &quot;Ubuntu&quot;, &quot;Cantarell&quot;, &quot;Fira Sans&quot;, &quot;Droid Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif;text-align:left;width:465px;">

<table width="100%" border="0" cellspacing="0" cellpadding="0" style="width:100% !important;">
  <tr><td align="center"><div><img src="https://assets.vercel.com/email/vercel.png" width="40" height="37" alt="Vercel" /></div><h1 style="color:#000;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;Roboto&quot;, &quot;Oxygen&quot;, &quot;Ubuntu&quot;, &quot;Cantarell&quot;, &quot;Fira Sans&quot;, &quot;Droid Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif;font-size:24px;font-weight:normal;margin:30px 0;padding:0;">Domain ownership changed</h1></td></tr>
</table>


<p style="color:#000;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;Roboto&quot;, &quot;Oxygen&quot;, &quot;Ubuntu&quot;, &quot;Cantarell&quot;, &quot;Fira Sans&quot;, &quot;Droid Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif;font-size:14px;line-height:24px;">Hi sachipatankar,</p>

<p style="color:#000;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;Roboto&quot;, &quot;Oxygen&quot;, &quot;Ubuntu&quot;, &quot;Cantarell&quot;, &quot;Fira Sans&quot;, &quot;Droid Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif;font-size:14px;line-height:24px;">Another Vercel account has taken ownership of <a href="edc.pict.edu" style="color:#bd10e0;text-decoration:none;font-family:Menlo, Monaco, Lucida Console, Liberation Mono, DejaVu Sans Mono, Bitstream Vera Sans Mono, Courier New, monospace, serif;font-size:0.9em;" target="_blank">edc.pict.edu</a>. Previously, your Team (Sachi Patankar's projects) had added the domain to the project <a href="https://vercel.com/sachi-patankars-projects/edc" target="_blank" style="color:#067df7;text-decoration:none;">edc</a> on <a href="https://vercel.com" target="_blank" style="color:#067df7;text-decoration:none;">Vercel</a>, but you no longer have access to it.</p>

<p style="color:#000;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;Roboto&quot;, &quot;Oxygen&quot;, &quot;Ubuntu&quot;, &quot;Cantarell&quot;, &quot;Fira Sans&quot;, &quot;Droid Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif;font-size:14px;line-height:24px;">If you are aware of another account using this domain, then no action is required. Otherwise, please talk to a Support Team member.</p>

<p style="color:#000;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;Roboto&quot;, &quot;Oxygen&quot;, &quot;Ubuntu&quot;, &quot;Cantarell&quot;, &quot;Fira Sans&quot;, &quot;Droid Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif;font-size:14px;line-height:24px;">Thank you.</p>

<hr style="border:none;border-top:1px solid #eaeaea;margin:26px 0;width:100%;"></hr>
<p style="color:#666666;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;Roboto&quot;, &quot;Oxygen&quot;, &quot;Ubuntu&quot;, &quot;Cantarell&quot;, &quot;Fira Sans&quot;, &quot;Droid Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif;font-size:12px;line-height:24px;">Vercel Inc. - <a href="https://vercel.com" target="_blank" style="color:#067df7;text-decoration:none;">vercel.com</a></p>
<p style="color:#666666;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, &quot;Roboto&quot;, &quot;Oxygen&quot;, &quot;Ubuntu&quot;, &quot;Cantarell&quot;, &quot;Fira Sans&quot;, &quot;Droid Sans&quot;, &quot;Helvetica Neue&quot;, sans-serif;font-size:12px;line-height:24px;">If you'd like to talk to a Support Team member, visit <a href="https://vercel.com/help" target="_blank" style="color:#067df7;text-decoration:none;">our Help page</a>.</p></div></td></tr>
</table>
</td></tr>
</table>

------=_Part_707696_1837884070.1760682382293--
"""

if __name__ == "__main__":
    # You can replace sample_email_text with your own raw email text
    analyze_email_header(sample_email_text)
    
    # Or, to read from a .eml file:
    # try:
    #     with open('my_email.eml', 'r') as f:
    #         file_content = f.read()
    #     analyze_email_header(file_content)
    # except FileNotFoundError:
    #     print("\n[!] To analyze a file, save it as 'my_email.eml' in the same directory.")


