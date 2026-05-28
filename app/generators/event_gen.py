import random
import uuid
from faker import Faker

fake =  Faker()
USER_POOL = [fake.uuid4() for _ in range(3)]
EVENT_POOL = ['page_view', 'search', 'add_to_cart', 'purchase_completed']
PAGES = [
    "home",
    "login",
    "search_results",
    "product_page",
    "cart",
    "checkout"
]
SEARCH_TERMS = [
    "headphones",
    "keyboard",
    "monitor",
    "gaming mouse",
    "desk lamp",
    "laptop stand",
    "webcam"
]
PRODUCT_CATALOG = {
    "headphones": 49.99,
    "keyboard": 79.99,
    "monitor": 199.99,
    "gaming mouse": 39.99,
    "desk lamp": 24.99,
    "laptop stand": 34.99,
    "webcam": 59.99
}

USER_SESSIONS ={}

def base_event(event_type,user_id,session_id):
    return {
        "user_id": user_id,
        "timestamp": fake.date_time_this_year().isoformat(),
        "event_id": str(uuid.uuid4()),
        "event_type": event_type,
        "session_id": session_id
    }

def page_view():
    return {
        "page_name": random.choice(PAGES)
    }

def search():
    return{
        "search_term": random.choice(SEARCH_TERMS)
    }

def add_to_cart():
    product = random.choice(list(PRODUCT_CATALOG.keys()))
    return {
        "item": product,
        "price": PRODUCT_CATALOG.get(product),
        "quantity": random.randint(1, 5)
    }
def purchase_completed():
    number_of_items = random.randint(1,5)
    cart = []
    cart_total = 0
    seen_products = {}
    for i in range(number_of_items):
        product = add_to_cart()
        if product.get("item") in seen_products:
            cart[seen_products[product.get("item")]]["quantity"] += 1
            continue
        cart.append(product)
        seen_products[product.get('item')] = len(cart) - 1
    
    for item in cart:
        cart_total += item.get("price") * item.get("quantity")
    
    return{
        "cart": cart,
        "total_price": round(cart_total,2)
    }
    
event_mapping = {
        "page_view": page_view,
        "search": search,
        "add_to_cart":add_to_cart,
        "purchase_completed":purchase_completed
    }

def get_next_event(last_event):
    rand = random.random()

    if last_event == None:
        return "login_event"
    elif last_event == "login_event":
        return "page_view"
    elif last_event == "page_view":
        if rand < 0.8:
            return "search"
        return "session_end"
    elif last_event == "search":
        if rand < 0.6:
            return "search"
        elif rand < 0.8:
            return "add_to_cart"
        return "session_end"
    elif last_event == "add_to_cart":
        if rand < 0.5:
            return "add_to_cart"
        if rand < 0.8:
            return "purchase_completed"
        return "session_end"
    elif last_event == "purchase_completed":
        return "session_end"
    

def generate_event():
    user_id = random.choice(USER_POOL)
    if user_id in USER_SESSIONS:
        last_event = USER_SESSIONS[user_id]["last_event"]
        session_id = USER_SESSIONS[user_id]["session_id"]
    else:
        session_id = str(uuid.uuid4())
        last_event =  None
    
   
    next_event = get_next_event(last_event)
   
    event = base_event(
        next_event
        ,user_id
        ,session_id
    )
    if next_event == 'session_end':
        del USER_SESSIONS[user_id]
        return event
    
    USER_SESSIONS[user_id] = {
        "session_id":session_id,
        "last_event": next_event
    }    
    
    if next_event in event_mapping:
        event.update(
            event_mapping[next_event]()
        )

    return event

if __name__ == "__main__":
    for _ in range(30):
        print(generate_event())