import sys
def main():
    file_name = sys.argv[1]

    with open(file_name) as file:
        User_info = file_read(file)

        failed_login_tally = tally_failed_logins(User_info)
        for ip, count in failed_login_tally.items():
            if count > 2:
                print(f"{ip}: {count}")

    

def file_read(info):
    failed_users = []
    for line in info:
        if "Failed password" in line:
            failed_users.append(line)
    return failed_users

def tally_failed_logins(list):
    tally = {}
    for user in list:
        words = user.split()
        for i in range(len(words)):
            if words[i] == "from":
                i = i+1
                ip_address = words[i]
                if ip_address not in tally:
                    tally[ip_address] = 1
                else:
                    tally[ip_address] += 1
    return tally



if __name__ == "__main__":
    main()
