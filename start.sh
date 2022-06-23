_log_file="./logs/log_week_$(date +'%U').log"

docker-compose --file './docker-compose.yml' up --build | tee -a "$_log_file"
