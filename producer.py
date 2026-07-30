import json
import time
import pandas as pd
from kafka import KafkaProducer

# Create Kafka Producer
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Read CSV file
df = pd.read_csv("online_retail.csv")

print(f"Total Records: {len(df)}")

# Send each row to Kafka
for index, row in df.head(5000).iterrows():
    producer.send("online_retail", row.to_dict())

    if (index + 1) % 1000 == 0:
        print(f"Sent {index + 1} records")

    # Delay to simulate streaming
    # time.sleep(0.1)

producer.flush()

print("All records sent successfully!")