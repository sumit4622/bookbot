

def get_text_count(string):
    split = string.split()
    num_words = 0
    for wors in split:
        num_words += 1


    return num_words

def get_count_word(string):
    lower_string = string.lower()

    new_dis = {}

    for data in lower_string:
        
        if data in new_dis:
            new_dis[data] += 1
        else:
            new_dis[data] = 1

    return new_dis

def post_higest_count_of_alpabhat(disct_of_number):
    store_data_dist = []
    for item in disct_of_number:
        store_data_dist.append({
            'char': item,
            'num': disct_of_number[item]
        })
    store_data_dist.sort(reverse=True, key=sort_on)
    return store_data_dist
    
def sort_on(dict_item):
        return dict_item['num']
    
    
    






