"""Create the Kafka topic the project streams through.

Run on the course cluster:   python3 scripts/create_topics.py
Run against a local Kafka:   python3 scripts/create_topics.py --bootstrap localhost:9092

The cluster is shared by the whole class, so our topic name starts with the
project name to avoid clashing with other groups.
"""
import argparse

from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import TopicAlreadyExistsError

from common.contracts import KAFKA_TOPIC_PREFIX, KAFKA_TOPICS
from common.settings import KAFKA_BOOTSTRAP

parser = argparse.ArgumentParser()
parser.add_argument('--bootstrap', default=KAFKA_BOOTSTRAP, help='comma-separated Kafka servers')
parser.add_argument('--topic', default=KAFKA_TOPICS['master'])
parser.add_argument('--partitions', type=int, default=1,
                    help='1 keeps every message in one ordered log, simplest to reason about')
args = parser.parse_args()

admin = KafkaAdminClient(bootstrap_servers=args.bootstrap.split(','))
try:
    admin.create_topics([NewTopic(name=args.topic, num_partitions=args.partitions, replication_factor=1)])
    print('created topic', args.topic)
except TopicAlreadyExistsError:
    print('topic already exists:', args.topic)
print('topics on the server with our prefix:',
      sorted(t for t in admin.list_topics() if t.startswith(KAFKA_TOPIC_PREFIX)))
admin.close()
