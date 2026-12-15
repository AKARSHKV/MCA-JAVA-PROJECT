package com.snapsell.snapsell.service;

import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.Review;
import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.repository.ReviewRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class ReviewService {

    @Autowired
    private ReviewRepository reviewRepository;

    @Transactional
    public Review createReview(User reviewer, User seller, Listing listing, Integer rating, String comment) {
        Review r = new Review();
        r.setReviewer(reviewer);
        r.setSeller(seller);
        r.setListing(listing);
        r.setRating(rating);
        r.setComment(comment);
        return reviewRepository.save(r);
    }

    public List<Review> getReviewsForSeller(Long sellerId) {
        return reviewRepository.findBySellerIdOrderByCreatedAtDesc(sellerId);
    }

    public List<Review> getReviewsForListing(Long listingId) {
        return reviewRepository.findByListingIdOrderByCreatedAtDesc(listingId);
    }

    public boolean hasReviewed(Long reviewerId, Long listingId) {
        return reviewRepository.existsByReviewerIdAndListingId(reviewerId, listingId);
    }

    public Double getAverageRating(Long sellerId) {
        List<Review> reviews = reviewRepository.findBySellerIdOrderByCreatedAtDesc(sellerId);
        if (reviews.isEmpty()) return 0.0;
        double sum = 0;
        for (Review r : reviews) {
            sum += r.getRating();
        }
        return sum / reviews.size();
    }

    public int getReviewCount(Long sellerId) {
        return reviewRepository.findBySellerIdOrderByCreatedAtDesc(sellerId).size();
    }
}