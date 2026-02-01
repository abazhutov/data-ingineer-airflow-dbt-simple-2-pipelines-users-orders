select
    user_id,
    email,
    created_at
from {{ ref('stg_users') }}