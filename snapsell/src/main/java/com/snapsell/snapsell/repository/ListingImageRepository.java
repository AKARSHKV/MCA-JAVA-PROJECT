package com.snapsell.snapsell.repository;

import com.snapsell.snapsell.entity.ListingImage;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface ListingImageRepository extends JpaRepository<ListingImage, Long> {

    List<ListingImage> findByListingId(Long listingId);

    void deleteByListingId(Long listingId);
}