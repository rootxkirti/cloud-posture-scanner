import boto3

'''
def get_ec2_instances():
    ec2_client = boto3.client("ec2")

    response = ec2_client.describe_instances()

    return response
'''
#after data transformation 

def get_ec2_instances():
    ec2_client = boto3.client("ec2")

    response = ec2_client.describe_instances()

    instances = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:

            instance_data = {
                "instance_id": instance["InstanceId"],
                "instance_type": instance["InstanceType"],
                "region": ec2_client.meta.region_name,
                "public_ip": instance.get("PublicIpAddress"),
                "security_groups": [
                    sg["GroupName"]
                    for sg in instance.get("SecurityGroups", [])
                ],
            }

            instances.append(instance_data)

    return instances