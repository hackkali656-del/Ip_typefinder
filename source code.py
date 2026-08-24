print("=" * 50)
print("          IP SUBNET CALCULATOR")
print("=" * 50)

ip_input = input("Enter IP with CIDR (example: 192.168.10.25/24): ")

# Separate IP and CIDR
parts = ip_input.split("/")
ip = parts[0]
cidr = int(parts[1])

# Separate the four octets
octets = ip.split(".")

o1 = int(octets[0])
o2 = int(octets[1])
o3 = int(octets[2])
o4 = int(octets[3])

# Create subnet mask
if cidr == 8:
    m1, m2, m3, m4 = 255, 0, 0, 0
elif cidr == 16:
    m1, m2, m3, m4 = 255, 255, 0, 0
elif cidr == 24:
    m1, m2, m3, m4 = 255, 255, 255, 0
elif cidr == 25:
    m1, m2, m3, m4 = 255, 255, 255, 128
elif cidr == 26:
    m1, m2, m3, m4 = 255, 255, 255, 192
elif cidr == 27:
    m1, m2, m3, m4 = 255, 255, 255, 224
elif cidr == 28:
    m1, m2, m3, m4 = 255, 255, 255, 240
elif cidr == 29:
    m1, m2, m3, m4 = 255, 255, 255, 248
elif cidr == 30:
    m1, m2, m3, m4 = 255, 255, 255, 252
else:
    print("This version supports /8, /16, /24 and /25 to /30.")
    exit()

print("\nSubnet Mask:")
print(m1, m2, m3, m4, sep=".")

# Calculate network address
n1 = o1 & m1
n2 = o2 & m2
n3 = o3 & m3
n4 = o4 & m4

# Calculate broadcast address
b1 = n1 | (255 - m1)
b2 = n2 | (255 - m2)
b3 = n3 | (255 - m3)
b4 = n4 | (255 - m4)

print("Network Address:")
print(n1, n2, n3, n4, sep=".")

print("Broadcast Address:")
print(b1, b2, b3, b4, sep=".")

# First and last host
if cidr <= 30:
    first = [n1, n2, n3, n4]
    first[3] += 1

    last = [b1, b2, b3, b4]
    last[3] -= 1

    print("First Host:")
    print(*first, sep=".")

    print("Last Host:")
    print(*last, sep=".")

# Private/Public check
if (o1 == 10) or \
   (o1 == 192 and o2 == 168) or \
   (o1 == 172 and 16 <= o2 <= 31):

    print("IP Type: Private")
else:
    print("IP Type: Public")

print("=" * 50)