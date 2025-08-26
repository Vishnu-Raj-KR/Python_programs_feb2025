import random
lottery_tickets= random.sample(range(1000,4000) ,100)
winners=random.sample(lottery_tickets,2)
print("All Lotteryb Tickets  :",lottery_tickets)
print("Winners are",winners)