create table `user`(
  id int primary key auto_increment,
  username varchar(50) not null unique,
  password_hash varchar(255) not null,
  created_at datetime not null default current_timestamp
) engine=innodb default charset=utf8mb4;

create table posts(
  id int primary key auto_increment,
  user_id int not null,
  title varchar(200) not null,
  content text not null,
  img_name varchar(255) default null,
  created_at datetime not null default current_timestamp,
  constraint fk_posts_user foreign key (user_id) references `user`(id)
) engine=innodb default charset=utf8mb4;

create table comments(
  id int primary key auto_increment,
  post_id int not null,
  user_id int not null,
  content text not null,
  parent_id int null,
  created_at datetime not null default current_timestamp,
  constraint fk_c_post foreign key (post_id) references posts(id) on delete cascade,
  constraint fk_c_user foreign key (user_id) references `user`(id),
  constraint fk_c_parent foreign key (parent_id) references comments(id) on delete cascade
) engine=innodb default charset=utf8mb4;

create table token_logs(
  id int primary key auto_increment,
  user_id int not null,
  model varchar(32) not null,
  prompt_tokens int not null default 0,
  cache_hit_tokens int not null default 0,
  cache_miss_tokens int not null default 0,
  completion_tokens int not null default 0,
  total_tokens int not null default 0,
  tool_names varchar(200) default null,
  duration_ms int not null default 0,
  created_at datetime not null default current_timestamp,
  constraint fk_tl_user foreign key (user_id) references `user`(id)
) engine=innodb default charset=utf8mb4;
