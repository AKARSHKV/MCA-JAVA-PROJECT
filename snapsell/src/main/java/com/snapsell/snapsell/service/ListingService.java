package com.snapsell.snapsell.service;

import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.ListingImage;
import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.repository.ListingImageRepository;
import com.snapsell.snapsell.repository.ListingRepository;
import com.snapsell.snapsell.util.FileUploadUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.util.List;

@Service
public class ListingService {

    @Autowired
    private ListingRepository listingRepository;

    @Autowired
    private ListingImageRepository listingImageRepository;

    private static final String UPLOAD_DIR = "uploads";

    public Listing createListing(Listing listing, MultipartFile imageFile, User seller) throws IOException {
        listing.setSeller(seller);
        listing.setStatus(Listing.Status.AVAILABLE);
        Listing saved = listingRepository.save(listing);

        if (imageFile != null && !imageFile.isEmpty()) {
            String fileName = FileUploadUtil.saveFile(UPLOAD_DIR, imageFile);

            ListingImage img = new ListingImage();
            img.setListing(saved);
            img.setImageUrl("/uploads/" + fileName);
            img.setIsPrimary(true);
            listingImageRepository.save(img);
        }

        return saved;
    }

    public List<Listing> getAllAvailable() {
        return listingRepository.findByStatus(Listing.Status.AVAILABLE);
    }

    public List<Listing> getByCategory(Long categoryId) {
        return listingRepository.findByCategoryIdAndStatus(categoryId, Listing.Status.AVAILABLE);
    }

    public List<Listing> search(String keyword) {
        return listingRepository.findByTitleContainingIgnoreCaseAndStatus(keyword, Listing.Status.AVAILABLE);
    }

    public List<Listing> getBySeller(User seller) {
        return listingRepository.findBySeller(seller);
    }

    public Listing getById(Long id) {
        return listingRepository.findById(id).orElse(null);
    }

    public void markAsSold(Long id, User currentUser) {
        Listing listing = getById(id);
        if (listing != null && listing.getSeller().getId().equals(currentUser.getId())) {
            listing.setStatus(Listing.Status.SOLD);
            listingRepository.save(listing);
        }
    }

    public void delete(Long id, User currentUser) {
        Listing listing = getById(id);
        if (listing != null && listing.getSeller().getId().equals(currentUser.getId())) {
            listingRepository.delete(listing);
        }
    }

    public String getPrimaryImage(Listing listing) {
        if (listing.getImages() == null || listing.getImages().isEmpty()) {
            return null;
        }
        return listing.getImages().stream()
                .filter(i -> Boolean.TRUE.equals(i.getIsPrimary()))
                .findFirst()
                .map(ListingImage::getImageUrl)
                .orElse(listing.getImages().get(0).getImageUrl());
    }
}