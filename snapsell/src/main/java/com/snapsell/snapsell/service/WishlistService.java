package com.snapsell.snapsell.service;

import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.entity.Wishlist;
import com.snapsell.snapsell.repository.ListingRepository;
import com.snapsell.snapsell.repository.WishlistRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
public class WishlistService {

    @Autowired
    private WishlistRepository wishlistRepository;

    @Autowired
    private ListingRepository listingRepository;

    @Transactional
    public boolean add(User user, Listing listing) {
        // Check if it's already in the wishlist
        if (wishlistRepository.existsByUserIdAndListingId(user.getId(), listing.getId())) {
            return false;
        }
        
        // Fetch the managed entity from the database to prevent "detached entity" errors
        Listing managedListing = listingRepository.findById(listing.getId()).orElse(null);
        
        if (managedListing != null) {
            Wishlist w = new Wishlist();
            w.setUser(user);
            w.setListing(managedListing);
            wishlistRepository.save(w);
            return true;
        }
        
        return false;
    }

    @Transactional
    public void remove(User user, Listing listing) {
        wishlistRepository.deleteByUserIdAndListingId(user.getId(), listing.getId());
    }

    public List<Wishlist> getUserWishlist(User user) {
        return wishlistRepository.findByUserIdOrderByAddedAtDesc(user.getId());
    }

    public boolean isInWishlist(User user, Listing listing) {
        return wishlistRepository.existsByUserIdAndListingId(user.getId(), listing.getId());
    }

    public long countForUser(User user) {
        return wishlistRepository.findByUserIdOrderByAddedAtDesc(user.getId()).size();
    }
}