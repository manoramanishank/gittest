import json
import boto3

def lambda_handler(event, context):
  client=boto3.client('ec2')
  response=client.run_instances(
    ImageId='ami-096ef200a877f36af',
    InstanceType='t2.micro',
    MinCount=2,
    MaxCount=10
  )
print('server created   ')
