from backend.agents.foundry_agent import (
    call_foundry_agent
)

response = call_foundry_agent({

    "revenue":
        5000000,

    "customer_churn":
        "High",

    "supplier_delays":
        "Increasing"
})

print(response)