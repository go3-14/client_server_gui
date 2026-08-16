import ftplib

print("--- Simple FTP Client ---")
host = input("Enter FTP Server Host (e.g., localhost): ")
user = input("Enter Username: ")
passwd = input("Enter Password: ")

ftp = ftplib.FTP()
ftp.connect(host, 21)
ftp.login(user, passwd)
print("Connected successfully!\n")

print("--- Server Directory Listing ---")
ftp.retrlines('LIST')
print("--------------------------------\n")

local_upload_path = input("Enter local path of file to UPLOAD (e.g., screenshot.png): ")
remote_upload_name = input("Enter destination name for server (e.g., lab_upload.png): ")

with open(local_upload_path, 'rb') as file:
    ftp.storbinary(f'STOR {remote_upload_name}', file)
print("Upload complete!\n")

remote_download_name = input("Enter remote file name to DOWNLOAD: ")
local_download_path = input("Enter local destination path to save it as: ")

with open(local_download_path, 'wb') as file:
    ftp.retrbinary(f'RETR {remote_download_name}', file.write)
print("Download complete!\n")

ftp.quit()
print("Disconnected.")