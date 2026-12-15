package com.snapsell.snapsell.repository;

import com.snapsell.snapsell.entity.Review;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ReviewRepository extends JpaRepository<Review, Long> {

    List<Review> findBySellerIdOrderByCreatedAtDesc(Long sellerId);

    List<Review> findByListingIdOrderByCreatedAtDesc(Long listingId);

    boolean existsByReviewerIdAndListingId(Long reviewerId, Long listingId);
}
