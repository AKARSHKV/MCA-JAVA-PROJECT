package com.snapsell.snapsell.repository;

import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.User;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ListingRepository extends JpaRepository<Listing, Long> {

    List<Listing> findBySeller(User seller);

    List<Listing> findByStatus(Listing.Status status);

    List<Listing> findByCategoryIdAndStatus(Long categoryId, Listing.Status status);

    List<Listing> findByTitleContainingIgnoreCaseAndStatus(String keyword, Listing.Status status);
}