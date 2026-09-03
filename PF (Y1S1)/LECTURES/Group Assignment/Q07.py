category_discount = 0
group_discount = 0

if customer_category == 1:
    category_discount = 0

elif customer_category == 2:
    category_discount = (ticket_sum * 10 / 100)

elif customer_category == 3:
    category_discount = (ticket_sum * 15 / 100)

if num_of_tickets >= 4:
    group_discount = (ticket_sum * 5 / 100)

tot_discount = category_discount + group_discount
