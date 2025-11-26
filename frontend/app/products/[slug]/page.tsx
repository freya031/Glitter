'use client';

import { useEffect, useState, use } from 'react';
import Image from 'next/image';
import Link from 'next/link';
import { productApi } from '@/lib/api';
import { Product } from '@/types';

export default function ProductDetailPage({ params }: { params: Promise<{ slug: string }> }) {
  const resolvedParams = use(params);
  const [product, setProduct] = useState<Product | null>(null);
  const [selectedImage, setSelectedImage] = useState<string>('');
  const [loading, setLoading] = useState(true);
  const [quantity, setQuantity] = useState(1);

  useEffect(() => {
    async function fetchProduct() {
      try {
        const data = await productApi.getBySlug(resolvedParams.slug);
        setProduct(data);
        setSelectedImage(data.main_image);
      } catch (error) {
        console.error('Error fetching product:', error);
      } finally {
        setLoading(false);
      }
    }

    fetchProduct();
  }, [resolvedParams.slug]);

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary"></div>
      </div>
    );
  }

  if (!product) {
    return (
      <div className="container-custom py-20 text-center">
        <h1 className="text-2xl font-bold mb-4">Product not found</h1>
        <Link href="/products" className="btn-primary">
          Back to Products
        </Link>
      </div>
    );
  }

  const images = product.images ? JSON.parse(product.images) : [product.main_image];
  // Use the image path directly (already in /images/products/)
  const imageUrl = selectedImage;

  return (
    <div className="container-custom py-12">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
        {/* Image Gallery */}
        <div>
          <div className="aspect-square relative bg-gray-100 rounded-sm mb-4 overflow-hidden">
            <Image
              src={imageUrl}
              alt={product.name}
              fill
              className="object-cover"
              priority
            />
          </div>
          {images.length > 1 && (
            <div className="grid grid-cols-4 gap-3">
              {images.map((img: string, index: number) => (
                <button
                  key={index}
                  onClick={() => setSelectedImage(img)}
                  className={`aspect-square relative bg-gray-100 rounded-sm overflow-hidden border-2 transition-colors ${
                    selectedImage === img ? 'border-primary' : 'border-transparent'
                  }`}
                >
                  <Image
                    src={img}
                    alt={`${product.name} ${index + 1}`}
                    fill
                    className="object-cover"
                  />
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Product Info */}
        <div>
          {product.is_bestseller && (
            <span className="inline-block bg-primary text-white text-xs px-3 py-1 rounded-sm mb-4">
              BESTSELLER
            </span>
          )}
          <h1 className="font-serif text-3xl md:text-4xl font-bold mb-4">
            {product.name}
          </h1>
          {product.material && (
            <p className="text-gray-600 mb-6">{product.material}</p>
          )}
          <p className="text-3xl font-bold mb-8">${product.price.toFixed(2)}</p>

          <div className="prose max-w-none mb-8">
            <p className="text-gray-700">{product.description}</p>
          </div>

          {/* Quantity Selector */}
          <div className="mb-8">
            <label className="block text-sm font-medium mb-2">Quantity</label>
            <div className="flex items-center space-x-4">
              <button
                onClick={() => setQuantity(Math.max(1, quantity - 1))}
                className="w-10 h-10 border border-gray-300 rounded-sm hover:bg-gray-100 transition-colors"
              >
                -
              </button>
              <span className="w-12 text-center">{quantity}</span>
              <button
                onClick={() => setQuantity(Math.min(product.stock, quantity + 1))}
                className="w-10 h-10 border border-gray-300 rounded-sm hover:bg-gray-100 transition-colors"
                disabled={quantity >= product.stock}
              >
                +
              </button>
            </div>
            {product.stock < 10 && (
              <p className="text-sm text-orange-600 mt-2">
                Only {product.stock} left in stock
              </p>
            )}
          </div>

          {/* Add to Cart Button */}
          <button
            className="btn-primary w-full mb-4"
            disabled={product.stock === 0}
          >
            {product.stock === 0 ? 'Out of Stock' : 'Add to Cart'}
          </button>

          {/* Product Details */}
          <div className="border-t border-gray-200 pt-8 space-y-4">
            <div>
              <h3 className="font-semibold mb-2">Product Details</h3>
              <ul className="text-sm text-gray-600 space-y-1">
                {product.material && <li>Material: {product.material}</li>}
                <li>SKU: {product.id.toString().padStart(6, '0')}</li>
                {product.category && <li>Category: {product.category.name}</li>}
              </ul>
            </div>
            <div>
              <h3 className="font-semibold mb-2">Care Instructions</h3>
              <p className="text-sm text-gray-600">
                Store in a cool, dry place. Clean with a soft cloth. Avoid contact with
                perfumes and chemicals.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
