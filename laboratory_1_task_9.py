def unique_symbols(string):
    collection_unique_symbols = []
    for i in string:
        if i.isalpha() is False:
            collection_unique_symbols.append(i)
    return collection_unique_symbols


user_res = input(
    "Hello\nThis program finds words in a string, where a word is any set of letters.\nEnter a string: "
)

while user_res.lower() != "stop":
    collect_uniq_symbols = unique_symbols(user_res)

    for j in set(collect_uniq_symbols):
        user_res = user_res.replace(j, " ")

    user_res_collect = user_res.split(" ")
    maxx = user_res_collect[0]

    for k in user_res_collect:
        if len(k) > len(maxx):
            maxx = k

    print(f"The biggest word is {maxx} long {len(maxx)}")
    user_res = input("Enter a string or stop: ")

print("the program is completed")
