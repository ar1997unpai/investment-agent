from dbOperations import add_single_transaction, add_multiple_transactions,show_all_withdrawals,total_withdrawals


# myList = [
#     {"date":"14th March 2026","Amount":10800},
#     {"date":"14th March 2026","Amount":34000},
# ]
# x = add_multiple_transactions(myList)
# print(x)

trans = total_withdrawals()
print(trans["message"])

# val = {"date":"19th December 2025","Amount":20800}
# x = add_single_transaction(val)
# print(x)

# try:
#     name_Collection = []
#     for x in collection.find({},{"name":1,"_id":0,"status":1}):
#         #print(x["name"])
#         if x["name"]:
#             name_Collection.append(x["name"])


#     #print(name_Collection)
#     data = np.array(name_Collection)
#     print(pd.DataFrame(data))
# except TypeError as e:
#     print(e)