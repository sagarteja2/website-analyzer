import subprocess, requests, time, os

def analyze_website(url):
    print(f"Starting analysis for: {url}")

    pcap_file = "capture.pcap"

    # 1️⃣ Start Tshark capture
    tshark_cmd = ["tshark", "-a", "duration:10", "-w", pcap_file]
    tshark_proc = subprocess.Popen(tshark_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    # 2️⃣ Visit the website
    try:
        requests.get(url, timeout=8)
    except Exception as e:
        print("Error visiting website:", e)

    # Wait for Tshark to finish capture
    tshark_proc.wait()

    # 3️⃣ Analyze captured packets
    verdict = analyze_pcap(pcap_file)

    # Clean up
    if os.path.exists(pcap_file):
        os.remove(pcap_file)

    return verdict


def analyze_pcap(pcap_file):
    # Extract basic protocol info
    cmd = ["tshark", "-r", pcap_file, "-T", "fields", "-e", "_ws.col.Protocol"]
    try:
        output = subprocess.check_output(cmd).decode().splitlines()
    except:
        return "Error analyzing packets"

    # Simple heuristic rules
    if not output:
        return "No network activity detected"
    if "HTTP" in output and "TLSv1.3" not in output:
        return "⚠️ Suspicious: Unencrypted HTTP traffic detected"
    if output.count("DNS") > 15:
        return "⚠️ Suspicious: Excessive DNS queries"
    return "✅ Likely Safe: Secure HTTPS traffic observed"
