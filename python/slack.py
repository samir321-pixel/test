# Import necessary libraries

'''
Objective:
The objective of the code is to make a request to the Slack API endpoint at regular intervals using the `schedule`
library in Python. The response from the API is printed to the console.

Why it is needed:
This code might be needed for monitoring the conversations happening in a particular channel on Slack.
By making regular requests to the API, the code can keep track of the new messages and perform some action based
on the content of the messages.

What is required:
To run this code, the following is required:
- A valid Slack API token with appropriate permissions to access the conversations API
- Python 3.x installed on the system
- The `requests` and `schedule` libraries installed in Python

Workflow:
1. Import necessary libraries
2. Define the `run` function that makes a request to the Slack API and prints the response to the console.
3. Schedule the `run` function to be executed every 10 seconds using the `schedule` library.
4. Start an infinite loop that checks for any scheduled tasks using `schedule.run_pending()`.
5. Sleep for 1 second between each check.
6. If an exception occurs, print the error message and terminate the Python process using `subprocess.run(["sudo", "pkill", "python"])`.

Testing cycle:
1. Unit testing: Test the `run` function to ensure that it makes a request to the Slack API and prints the response to the console.
2. Integration testing: Test the integration between the `schedule` library and the `run` function to ensure that the
`run` function is executed at regular intervals.
3. System testing: Test the system as a whole to ensure that the code is able to monitor the Slack channel and
perform the desired action based on the content of the messages.

Security points:
1. Ensure that the Slack API token is stored securely and is not exposed to unauthorized users.
2. Use HTTPS instead of HTTP to make the API request to ensure that the data is encrypted.
3. Limit the permissions of the API token to only the required scope to minimize the risk of unauthorized access.

Additional notes:
1. It is recommended to run this code as a background process to ensure that it runs continuously.
2. To stop the process, use the `Ctrl + C` command in the terminal.
3. Ensure that the system clock is accurate to ensure that the scheduled tasks are executed at the desired intervals.

Impact:
The impact of the code is limited to the system where it is executed. It might consume some system resources
like CPU and memory, but it is unlikely to have a significant impact on the performance of the system.

Expected result:
The expected result of the code is that it will make regular requests to the Slack API endpoint,
print the response to the console, and execute any other action that is defined in the `run` function.

Unexpected results:
Some possible unexpected results are:
1. The API endpoint might change, causing the code to fail.
2. The API token might expire or become invalid, causing the code to fail.
3. The system clock might be inaccurate, causing the scheduled tasks to be executed at incorrect intervals.


Design Process:
The code is a simple Python script that uses the schedule library to run the run() function every 10 seconds.
The run() function makes an API call to the Slack API using the requests library and prints the response.
'''
import schedule, requests, time, datetime, subprocess


# Define run function
def run():
    try:
        # Slack API endpoint
        url = "https://slack.com/api/conversations.replies?channel=C04EHHQTV5Z&ts=1683027877.075909"
        # Payload data
        payload = 'channel=C04F7BWF6SC&ts=1681196807.656339'
        # Headers for API request
        headers = {
            'Authorization': 'Bearer xoxb-4487104118118-5049951563506-4P4NJxZYqBKriyQGlOARVRlp',
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        # Make GET request to API
        response = requests.request("GET", url, headers=headers, data=payload)
        # Print response text
        print(response.text)
    except Exception as e:
        # Print error message
        print(e)


# Schedule run function to be executed every 10 seconds
schedule.every(10).seconds.do(run)

# Loop indefinitely and execute scheduled tasks
while True:
    try:
        # Check if there are any scheduled tasks and execute them
        schedule.run_pending()

        # Delay between checks
        time.sleep(1)
    except Exception as e:
        # Print error message and kill Python process
        print("Exception Occured: ", e)
        terminate = subprocess.run(["sudo", "pkill", "python"])
