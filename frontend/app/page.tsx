'use client';

import { useEffect, useState } from 'react';
import Image from 'next/image';
import Link from 'next/link';
import ProductCard from '@/components/ProductCard';
import { productApi } from '@/lib/api';
import { Product } from '@/types';

export default function Home() {
  const [featuredProducts, setFeaturedProducts] = useState<Product[]>([]);
  const [bestsellers, setBestsellers] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchProducts() {
      try {
        const [featured, bestsellersData] = await Promise.all([
          productApi.getAll({ is_featured: true, limit: 4 }),
          productApi.getAll({ is_bestseller: true, limit: 6 }),
        ]);
        setFeaturedProducts(featured.products);
        setBestsellers(bestsellersData.products);
      } catch (error) {
        console.error('Error fetching products:', error);
      } finally {
        setLoading(false);
      }
    }

    fetchProducts();
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary"></div>
      </div>
    );
  }

  return (
    <div>
      {/* Hero Section */}
      <section className="relative h-[70vh] md:h-[80vh] flex items-center justify-center overflow-hidden">
        <div className="absolute inset-0">
          <Image
            src="/images/cover.jpg"
            alt="GlitterAI Cover"
            fill
            className="object-cover"
            priority
          />
          <div className="absolute inset-0 bg-black bg-opacity-20"></div>
        </div>
        <div className="relative z-10 text-center text-white px-4">
          <h1 className="font-serif text-4xl md:text-6xl lg:text-7xl font-bold mb-4 tracking-tight">
            Elegance is never
            <br />
            out of time.
          </h1>
          <p className="text-lg md:text-xl mb-8 max-w-2xl mx-auto">
            Discover our exquisite collection of handcrafted luxury jewelry
          </p>
          <Link
            href="/products"
            className="inline-block bg-white text-primary px-8 py-3 rounded-sm font-medium hover:bg-gray-100 transition-colors"
          >
            Shop Collection
          </Link>
        </div>
      </section>

      {/* Featured Products */}
      {featuredProducts.length > 0 && (
        <section className="container-custom py-16 md:py-24">
          <div className="text-center mb-12">
            <h2 className="font-serif text-3xl md:text-4xl font-bold mb-3">
              Featured Collection
            </h2>
            <p className="text-gray-600 max-w-2xl mx-auto">
              Handpicked pieces that embody timeless elegance and exceptional craftsmanship
            </p>
          </div>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6 md:gap-8">
            {featuredProducts.map((product) => (
              <ProductCard key={product.id} product={product} />
            ))}
          </div>
        </section>
      )}

      {/* Bestsellers */}
      {bestsellers.length > 0 && (
        <section className="bg-gray-50 py-16 md:py-24">
          <div className="container-custom">
            <div className="text-center mb-12">
              <h2 className="font-serif text-3xl md:text-4xl font-bold mb-3">
                Bestsellers
              </h2>
              <p className="text-gray-600 max-w-2xl mx-auto">
                Our most loved pieces, cherished by jewelry enthusiasts worldwide
              </p>
            </div>
            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6 md:gap-8">
              {bestsellers.slice(0, 4).map((product) => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>
            <div className="text-center mt-12">
              <Link
                href="/products"
                className="inline-block btn-secondary"
              >
                View All Products
              </Link>
            </div>
          </div>
        </section>
      )}

      {/* About Section */}
      <section className="container-custom py-16 md:py-24">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-12 items-center">
          <div>
            <h2 className="font-serif text-3xl md:text-4xl font-bold mb-6">
              Crafted with Passion
            </h2>
            <p className="text-gray-600 mb-4">
              Each piece in our collection is meticulously handcrafted using the finest materials
              and ethically sourced gemstones. Our artisans combine traditional techniques with
              contemporary design to create jewelry that tells a story.
            </p>
            <p className="text-gray-600 mb-6">
              From delicate pearls to vibrant sapphires, every creation reflects our commitment
              to excellence and sustainability.
            </p>
            <a href="/about" className="btn-primary">
              Our Story
            </a>
          </div>
          <div className="grid grid-cols-2 gap-4">
            <div className="space-y-4">
              <div className="aspect-square bg-gray-200 rounded-sm"></div>
              <div className="aspect-square bg-gray-200 rounded-sm"></div>
            </div>
            <div className="space-y-4 mt-8">
              <div className="aspect-square bg-gray-200 rounded-sm"></div>
              <div className="aspect-square bg-gray-200 rounded-sm"></div>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}
