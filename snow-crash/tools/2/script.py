import subprocess

output = subprocess.run(
    ["tshark", "-r", f"./level02.pcap", "-z", "follow,tcp,hex,0"],
    capture_output=True,
    check=True,
).stdout.decode("utf-8").split("\n")

password = "".join(
    [line[-1] for line in output if line.startswith("000000")]
)

print(f"Flag: {password}")