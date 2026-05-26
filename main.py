import csv
import sys
from datetime import datetime
from io import StringIO

storage_servers = [
    {
        "server_id": "srv-us-east-001",
        "region": "us-east-1",
        "storage_used_tb": 145.5,
        "storage_capacity_tb": 500.0,
        "status": "active",
    },
    {
        "server_id": "srv-us-east-002",
        "region": "us-east-1",
        "storage_used_tb": 460.2,
        "storage_capacity_tb": 500.0,
        "status": "maintenance",
    },
    {
        "server_id": "srv-eu-west-014",
        "region": "eu-west-1",
        "storage_used_tb": 890.0,
        "storage_capacity_tb": 1000.0,
        "status": "warning",
    },
    {
        "server_id": "srv-ap-south-005",
        "region": "ap-south-1",
        "storage_used_tb": 50.0,
        "storage_capacity_tb": 250.0,
        "status": "active",
    },
    {
        "server_id": "srv-us-west-099",
        "region": "us-west-2",
        "storage_used_tb": 195.8,
        "storage_capacity_tb": 200.0,
        "status": "critical",
    },
    {
        "server_id": "srv-new-build-001",
        "region": "us-east-1",
        "storage_used_tb": 0.0,
        "storage_capacity_tb": 0.0,
        "status": "provisioning",
    },
]


def storage_servers_to_csv(servers, output=None):
    """Write storage_servers rows as CSV. Returns string if output is None."""
    if not servers:
        return ""

    fieldnames = list(servers[0].keys())
    if output is None:
        buffer = StringIO()
        writer = csv.DictWriter(buffer, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(servers)
        return buffer.getvalue()

    writer = csv.DictWriter(output, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    writer.writerows(servers)


def utilization_pct(used_tb, capacity_tb):
    """Return utilization %; 0% when capacity is unset (provisioning)."""
    if capacity_tb <= 0:
        return 0.0
    return (used_tb / capacity_tb) * 100


def print_server_health_report(servers):
    """Analyze storage_servers and print a formatted health & capacity report."""
    if not servers:
        print("No servers to report on.")
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_used = sum(s["storage_used_tb"] for s in servers)
    total_capacity = sum(s["storage_capacity_tb"] for s in servers)
    overall_util = utilization_pct(total_used, total_capacity)
    free_tb = total_capacity - total_used

    status_counts = {}
    for s in servers:
        status_counts[s["status"]] = status_counts.get(s["status"], 0) + 1

    enriched = []
    for s in servers:
        util = utilization_pct(s["storage_used_tb"], s["storage_capacity_tb"])
        enriched.append({**s, "util_pct": util})

    enriched.sort(key=lambda x: (-x["util_pct"], x["server_id"]))

    width = 72
    line = "=" * width
    thin = "-" * width

    print(line)
    print("SERVER HEALTH & CAPACITY REPORT".center(width))
    print(f"Generated: {now}".center(width))
    print(line)
    print()
    print("SUMMARY")
    print(thin)
    print(f"  Servers monitored     : {len(servers)}")
    print(f"  Total capacity        : {total_capacity:,.1f} TB")
    print(f"  Total used            : {total_used:,.1f} TB")
    print(f"  Total free            : {free_tb:,.1f} TB")
    print(f"  Overall utilization   : {overall_util:.1f}%")
    print()
    print("  Status breakdown:")
    for status in sorted(status_counts):
        print(f"    {status:<16}: {status_counts[status]}")
    print()

    print("SERVER DETAILS")
    print(thin)
    header = (
        f"{'Server ID':<20} {'Region':<12} {'Used':>8} {'Cap':>8} "
        f"{'Util %':>7} {'Status':<12}"
    )
    print(header)
    print(thin)
    for s in enriched:
        cap = s["storage_capacity_tb"]
        util_display = f"{s['util_pct']:>6.1f}%" if cap > 0 else "   N/A "
        print(
            f"{s['server_id']:<20} {s['region']:<12} "
            f"{s['storage_used_tb']:>7.1f}T {cap:>7.1f}T "
            f"{util_display} {s['status']:<12}"
        )
    print()

    attention = [
        s for s in enriched if s["status"] in ("critical", "warning", "maintenance")
    ]
    if attention:
        print("ATTENTION REQUIRED")
        print(thin)
        for s in attention:
            util = s["util_pct"]
            if s["status"] == "critical":
                note = "Over or at capacity limit - immediate action required."
            elif s["status"] == "warning":
                note = f"High utilization ({util:.1f}%) - plan expansion or cleanup."
            else:
                note = "Under maintenance - capacity may be unavailable."
            print(f"  [{s['status'].upper()}] {s['server_id']} ({s['region']})")
            print(f"           {note}")
        print()

    print(line)


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "--csv":
        out_path = sys.argv[2] if len(sys.argv) > 2 else None
        if out_path:
            with open(out_path, "w", newline="", encoding="utf-8") as f:
                storage_servers_to_csv(storage_servers, f)
        else:
            sys.stdout.write(storage_servers_to_csv(storage_servers))
    else:
        print_server_health_report(storage_servers)
