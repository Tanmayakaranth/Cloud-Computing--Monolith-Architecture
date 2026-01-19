from database import get_db

def checkout_logic():
    db = get_db()
    db.row_factory = None  

    events = db.execute("SELECT fee FROM events").fetchall()

    # Uncomment this line initially for the crash screenshot task
    # 1 / 0

    total = 0
    for e in events:
        # total+=e[0] --optimised code 
        fee = e[0]  #unoptimised code till fee-=1
        while fee > 0:
            total += 1
            fee -= 1

    return total
