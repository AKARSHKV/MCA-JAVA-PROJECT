package com.snapsell.snapsell.service;

import com.snapsell.snapsell.entity.Conversation;
import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.Message;
import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.repository.ConversationRepository;
import com.snapsell.snapsell.repository.MessageRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.Optional;

@Service
public class ChatService {

    @Autowired
    private ConversationRepository conversationRepository;

    @Autowired
    private MessageRepository messageRepository;

    @Transactional
    public Conversation startOrGetConversation(Listing listing, User buyer) {
        // If buyer is the seller, don't allow chatting with self
        if (listing.getSeller().getId().equals(buyer.getId())) {
            return null;
        }

        // Check if conversation already exists
        Optional<Conversation> existing =
                conversationRepository.findByListingIdAndBuyerId(listing.getId(), buyer.getId());
        if (existing.isPresent()) {
            return existing.get();
        }

        // Create new conversation
        Conversation conv = new Conversation();
        conv.setListing(listing);
        conv.setBuyer(buyer);
        conv.setSeller(listing.getSeller());
        return conversationRepository.save(conv);
    }

    @Transactional
    public Message sendMessage(Conversation conversation, User sender, String content) {
        Message msg = new Message();
        msg.setConversation(conversation);
        msg.setSender(sender);
        msg.setContent(content);
        msg.setIsRead(false);
        return messageRepository.save(msg);
    }

    public List<Conversation> getUserConversations(User user) {
        return conversationRepository.findByBuyerOrSellerOrderByCreatedAtDesc(user, user);
    }

    public Conversation getById(Long id) {
        return conversationRepository.findById(id).orElse(null);
    }

    public List<Message> getMessages(Long conversationId) {
        return messageRepository.findByConversationIdOrderBySentAtAsc(conversationId);
    }

    @Transactional
    public void markMessagesAsRead(Long conversationId) {
        List<Message> messages = messageRepository.findByConversationIdOrderBySentAtAsc(conversationId);
        for (Message m : messages) {
            if (!Boolean.TRUE.equals(m.getIsRead())) {
                m.setIsRead(true);
            }
        }
        messageRepository.saveAll(messages);
    }
}