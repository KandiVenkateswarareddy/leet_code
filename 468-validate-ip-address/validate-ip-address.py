class Solution(object):
    def validIPAddress(self, queryIP):
        if "." in queryIP:
            ipv4=queryIP.split(".")
            if len(ipv4)==4:
                for item in ipv4:
                    if not item.isdigit():
                        return "Neither"
                    if not (0 <= int(item) <= 255):
                        return "Neither"
                    if str(int(item)) != item:
                        return "Neither"
                return "IPv4"
            else:
                return "Neither"
        elif ":" in queryIP:
            ipv6 = queryIP.split(":")
            hex_digits = "0123456789abcdefABCDEF"
            if len(ipv6) == 8:
                for item in ipv6:
                    if not (1 <= len(item) <= 4):
                        return "Neither"
                    for c in item:
                        if c not in hex_digits:
                            return "Neither"

                return "IPv6"
            return "Neither"
        else:
            return "Neither"
    