SELECT topic
FROM stream_msgs
GROUP BY BINARY topic;
