class Solution(object):
    def validIPAddress(self, queryIP):
        if "." in queryIP:
            ipv4=queryIP.split(".")
            if len(ipv4)==4:
                if all(item.isdigit() and 0 <= int(item) <= 255 and str(int(item)) == item for item in ipv4):

                    return "IPv4"
                else:
                    return "Neither"
            else:
                return "Neither"
                

        elif ":" in queryIP:
            ipv6 = queryIP.split(":")
            hex_digits = "0123456789abcdefABCDEF"
            if len(ipv6) == 8:
                if all(1 <= len(item) <= 4 and all(c in hex_digits for c in item) for item in ipv6):
                    return "IPv6"
            return "Neither"
        else:
            return "Neither"
    