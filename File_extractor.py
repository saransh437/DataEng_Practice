import urllib
from urllib.request import urlopen

url = "https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_2010_12.zip"

output_file = "on_Time_Reporting_Carrier_On_Time_Performance_1987_present_2010_12.zip"

chunk_size = 1024 * 1024 *5



downloaded = 0
response = urlopen(url)

total_size = int(response.getheader("Content-Length"))
print(total_size)

with open(output_file, "wb") as file:

    while True:
       chunk = response.read(chunk_size)
       if not chunk:
            break
       file.write(chunk)
       downloaded += len(chunk)


    print("\nDownload Finished Successfully!")
