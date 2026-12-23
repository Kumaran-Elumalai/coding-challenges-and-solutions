def count_positives_sum_negatives(arr):
    pos_count, neg_sum = 0, 0
    if len(arr)==0:
        return []
    else:       
        for i in arr:
            if i > 0:
                pos_count = pos_count + 1
            elif i<0:
                neg_sum = neg_sum + i
    return [pos_count, neg_sum]
        