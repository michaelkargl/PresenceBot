_log_file="./log_week$(date +'%U').log"

docker-compose --file './docker-compose.yml' up --build | tee -a "$_log_file"
