def calculate_ticket_price(seats, timing, is_weekend):
  Baseprice = {
        "VIP": 500,
        "REGULAR": 300,
        "ECONOMY": 150
    }
  Timing = {
         "morning": 0.8,
        "afternoon": 1,
        "evening": 1.2,
        "night": 1.5
      
  }
  