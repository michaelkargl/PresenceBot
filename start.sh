echo "./start.sh [--environment <dev|prod>]"
_environment=$(
    [[ $# -eq 2 ]] && echo "$2" || echo "prod"
)
_base_dir=$(readlink -f .)
_environment_override_file="$_base_dir/docker-compose.$_environment.yml"
_base_compose_file="$_base_dir/docker-compose.base.yml"
_log_file="$_base_dir/logs/log_week_$(date +'%U').log"

docker compose \
    --file "$_base_compose_file" \
    --file "$_environment_override_file" \
    up --build --force-recreate | tee -a "$_log_file"
