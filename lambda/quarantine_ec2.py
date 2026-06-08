import boto3
import json

ec2 = boto3.client('ec2', region_name='ap-southeast-2')

QUARANTINE_SG_ID = 'sg-xxxxxxxxxx'
INSTANCE_ID = 'i-xxxxxxxxxx'

def lambda_handler(event, context):
    print(f"Alarm triggered — moving EC2 to quarantine SG")
    
    ec2.modify_instance_attribute(
        InstanceId=INSTANCE_ID,
        Groups=[QUARANTINE_SG_ID]
    )
    
    print(f"Instance {INSTANCE_ID} moved to quarantine SG {QUARANTINE_SG_ID}")
    return {
        'statusCode': 200,
        'body': json.dumps('EC2 quarantined successfully')
    }
