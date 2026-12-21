# Exercise 6
def find_overdraft_days(starting_balance, transactions_list):
    balance = starting_balance
    overdraft_days = []

    for i in range(len(transactions_list)):
        balance += transactions_list[i]
        if balance < 0:
            overdraft_days.append(i)

    return overdraft_days


# Exercise 7
def get_dry_spells(rainfall_list):
    
    dry_spells = []
    count = 0

    for item in rainfall_list:
        if item == 0:
            count += 1
        else:
            if count > 0:
                dry_spells.append(count)
                count = 0

    if count > 0:
        dry_spells.append(count)

    return dry_spells

def find_longest_dry_spell(rainfall_list):
    dry_spells = get_dry_spells(rainfall_list)
    if len(dry_spells) > 0:
        return max(dry_spells)
    else:
        return 0


# Exercise 8
def find_personal_bests(race_times_list):
    empty_list = []
    personal_bests = []

    for i in range(len(race_times_list)):
        if race_times_list[i] not in empty_list:
            empty_list.append(race_times_list[i])
            if min(empty_list) == race_times_list[i]:
                personal_bests.append(i)

    return personal_bests
