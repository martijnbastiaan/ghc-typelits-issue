{-# LANGUAGE NoImplicitPrelude #-}

{-# OPTIONS_GHC -fplugin GHC.TypeLits.KnownNat.Solver #-}
{-# OPTIONS_GHC -fplugin GHC.TypeLits.Extra.Solver #-}
{-# OPTIONS_GHC -fplugin GHC.TypeLits.Normalise #-}

module MyLib (safeSum) where

import Clash.Prelude

-- | A version of 'sum' that is guaranteed not to overflow.
-- safeSum ::
--   ( KnownNat n
--   , KnownNat m
--   , 1 <= n
--   ) =>
--   Vec n (Signed m) ->
--   Signed ((n - 1) + m)
-- safeSum = sum . map extend

-- | A version of 'sum' that is guaranteed not to overflow.
safeSum ::
  ( KnownNat n
  , KnownNat m
  , 1 <= n
  ) =>
  Vec n (Unsigned m) ->
  Unsigned (m + n - 1)
safeSum = sum . map extend