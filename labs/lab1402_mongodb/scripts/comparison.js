use shop_mongo;

// Топ-3 пользователей по сумме заказов.
db.orders.aggregate([
  { $unwind: "$items" },
  {
    $group: {
      _id: "$user_id",
      total_spent: { $sum: { $multiply: ["$items.quantity", "$items.price"] } }
    }
  },
  { $sort: { total_spent: -1 } },
  { $limit: 3 },
  {
    $lookup: {
      from: "users",
      localField: "_id",
      foreignField: "_id",
      as: "user"
    }
  },
  { $unwind: "$user" },
  {
    $project: {
      _id: 0,
      user_id: "$_id",
      full_name: "$user.full_name",
      total_spent: 1
    }
  }
]);

// Заказы с итоговой суммой и данными пользователя.
db.orders.aggregate([
  {
    $lookup: {
      from: "users",
      localField: "user_id",
      foreignField: "_id",
      as: "user"
    }
  },
  { $unwind: "$user" },
  {
    $addFields: {
      total_amount: {
        $sum: {
          $map: {
            input: "$items",
            as: "item",
            in: { $multiply: ["$$item.quantity", "$$item.price"] }
          }
        }
      }
    }
  },
  {
    $project: {
      _id: 0,
      order_id: "$_id",
      full_name: "$user.full_name",
      status: 1,
      order_date: 1,
      total_amount: 1
    }
  },
  { $sort: { total_amount: -1 } }
]);

