# receive Event object
# ↓
# serialize
# ↓
# put_record()
import boto3
CLIENT = boto3.client('kinesis')

def send_to_kinesis(event):
    shardKey = event.session_id
    eventByte = event.model_dump_json().encode('utf-8')
    streamName = 'ecommerce-events'
    response = CLIENT.put_record(
        StreamName = streamName,
        Data = eventByte,
        PartitionKey=shardKey
    )
    return response["ResponseMetadata"]["HTTPStatusCode"] == 200