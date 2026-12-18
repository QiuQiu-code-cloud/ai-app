START
问答题
正面: ref 和 reactive 的核心区别是什么？
背面: ref 可包任意类型，脚本里必须用 .value 读写，模板自动解包；reactive 只能包对象/数组，直接读写属性，但整体替换对象会丢失响应性。
Tags: D9 vue3 响应式
END

START
问答题
正面: reactive 为什么不能整体替换？怎么写才对？
背面: reactive 返回的是 Proxy，整体替换变量指向新对象后，模板仍持有旧 Proxy，响应链断裂。要改属性（state.list = [...]），或改用 ref。
Tags: D9 vue3 响应式 坑
END

START
问答题
正面: reactive 解构为什么会失去响应？怎么解决？
背面: 解构拿到的是普通值，不是 Proxy。用 toRefs() 把每个属性转成 ref 后再解构，或直接不解构用 state.xxx。
Tags: D9 vue3 坑
END

START
问答题
正面: computed 和 watch 分别用来做什么？
背面: computed 从响应式数据推导新值，有缓存、只读；watch 监听变化执行副作用（存本地、发请求、打日志），无返回值。
Tags: D9 vue3
END

START
问答题
正面: 父组件给子组件传数据、子组件通知父组件，分别用什么？
背面: 父传子用 props（defineProps）；子通知父用 emit（defineEmits）。子组件不能直接改 props。
Tags: D9 vue3 组件通信
END

START
问答题
正面: Pinia 解决什么问题？
背面: 跨页面、跨层级共享状态（登录用户、全局列表），避免 props 层层透传。本质是一个带类型的全局响应式 store。
Tags: D9 pinia 状态管理
END

START
问答题
正面: axios 封装通常分几层？各层职责是什么？
背面: 三层：http.ts 建实例并配请求/响应拦截器；todo.ts 写类型化业务接口函数；页面组件只调 todoApi.xxx()，不直接碰 axios。
Tags: D9 axios 封装
END

START
问答题
正面: axios 请求拦截器和响应拦截器各做什么？
背面: 请求拦截器统一加 token、请求头；响应拦截器统一处理错误（抽出后端 detail 转成人话）并让调用方 catch 到 Error。
Tags: D9 axios 封装
END

START
问答题
正面: Vite 为什么比 webpack 开发服务器启动快？
背面: 开发时不做全量打包，利用浏览器原生 ES 模块按需编译请求的文件；生产构建时才用 Rollup 打包。
Tags: D9 vite
END

START
问答题
正面: Vue3 中 import.meta.env.VITE_XXX 的自定义环境变量怎么声明类型？
背面: 在 src/env.d.ts 里扩展 ImportMetaEnv 接口，声明 readonly VITE_XXX?: string，TS 才不报错。
Tags: D9 vite typescript
END

START
问答题
正面: 为什么 npm run dev 能跑但 npm run build 报类型错误？
背面: dev 模式只做转译不做类型检查；build 脚本里跑了 vue-tsc --noEmit，才做完整类型检查。类型错误必须修，不能靠 dev 蒙混。
Tags: D9 vite typescript
END
