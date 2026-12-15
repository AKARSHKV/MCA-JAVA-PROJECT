package com.snapsell.snapsell.repository;

import com.snapsell.snapsell.entity.Conversation;
import com.snapsell.snapsell.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface ConversationRepository extends JpaRepository<Conversation, Long> {

    List<Conversation> findByBuyerOrSellerOrderByCreatedAtDesc(User buyer, User seller);

    Optional<Conversation> findByListingIdAndBuyerId(Long listingId, Long buyerId);
}