import urllib
from urllib.request import urlopen
import zipfile

chunk_size = 1024 * 1024 * 3

def downloadZipFile(year):

    for month in range(1, 13):

        url = "https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_{}_{}.zip".format(year, month)
        output_file = "On_Time_Reporting_Carrier_On_Time_Performance_1987_present_{}_{}.zip".format(year, month)

        response = urlopen(url)
        print(response)

        total_size = response.getheader("Content-Length")
        print(total_size)

        with open(output_file, "wb") as file:
            while True:
                chunk = response.read(chunk_size)
                if not chunk:
                    break
                file.write(chunk)

        print(output_file, "done")

    print("done")

# downloadZipFile(2010) toooooooooo calllllllllllllll this functionnnnnnnnn


def extract_files(year):

    for month in range(1, 13):

        zip_file = "On_Time_Reporting_Carrier_On_Time_Performance_1987_present_{}_{}.zip".format(year, month)
        with zipfile.ZipFile(zip_file, "r") as zip_ref:
            zip_ref.extractall("Extracted_Files")

        print(zip_file, "extracted")
    print("All files extracted")


extract_files(2010)    