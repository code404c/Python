import requests
import os


def send_quicker_action(action_id: str, data: str = '', to_user: str = None, code: str = None, to_device: str = '*'):
    to_user = to_user or os.getenv('QUICKER_TO_USER', '2220806351@qq.com')
    code = code or os.getenv('QUICKER_CODE', 'qnxMi2nHsO')
    
    if not to_user or not code:
        print("Error: to_user and code are required")
        return None
    
    # Build parameters
    params = {
        'toUser': to_user,
        'code': code,
        'operation': 'action',
        'action': action_id,
        'data': data,
        'toDevice': to_device
    }
    
    try:
        response = requests.get('https://push.getquicker.cn/to/quicker', params=params, timeout=10)
        statusText = "Failed"
        if response.status_code == 200:
            result = response.json()
            if result.get('isSuccess'):
                statusText = "Success"
            print(f"{statusText}: {result}")
            return result
        else:
            print(f"{statusText}: {response.status_code} {response.text}")
            return None
            
    except requests.RequestException as e:
        print(f"Request error: {e}")
        return None


def main():
    result = send_quicker_action(
        action_id='2bc5a0ba-3011-4d01-a1f3-3d9ba49d87f5',
        data='Hello from simplified script!'
    )


if __name__ == "__main__":
    main()