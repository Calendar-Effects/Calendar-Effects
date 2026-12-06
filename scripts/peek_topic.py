"""Print the first few messages in our Kafka topic, to check the producer works.

Run:   python3 scripts/peek_topic.py            (add --bootstrap localhost:9092 for local)
"""
import argparse

from kafka import KafkaConsumer

from common.contracts import KAFKA_TOPICS
from common.settings import KAFKA_BOOTSTRAP

parser = argparse.ArgumentParser()
parser.add_argument('--bootstrap', default=KAFKA_BOOTSTRAP)
parser.add_argument('--topic', default=KAFKA_TOPICS['master'])
parser.add_argument('-n', type=int, default=5)
args = parser.parse_args()

consumer = KafkaConsumer(args.topic, bootstrap_servers=args.bootstrap.split(','),
                         auto_offset_reset='earliest', consumer_timeout_ms=10000)
for i, msg in enumerate(consumer):
    print(msg.key.decode(), msg.value.decode())
    if i + 1 >= args.n:
        break
consumer.close()
