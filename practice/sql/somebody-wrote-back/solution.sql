SELECT COUNT(*) AS conversation_count
FROM (SELECT DISTINCT sender_id, channel
      FROM chat_msgs
      WHERE reply_to IS NOT NULL
      ) AS distinct_conversations;
